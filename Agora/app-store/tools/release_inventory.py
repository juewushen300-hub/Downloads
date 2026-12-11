#!/usr/bin/env python3
"""Local-only release inventory and approved asset extraction. Python 3.9+."""
import argparse
import hashlib
import json
import re
import stat
import struct
import zipfile
from pathlib import Path, PurePosixPath

def png_info(data):
    if data[:8] != b'\x89PNG\r\n\x1a\n' or data[12:16] != b'IHDR':
        raise ValueError("Not a PNG")
    w, h, depth, color = struct.unpack(">IIBB", data[16:26])
    pos, alpha = 8, color in (4, 6)
    while pos + 12 <= len(data):
        size = struct.unpack(">I", data[pos:pos+4])[0]
        kind = data[pos+4:pos+8]
        if pos + 12 + size > len(data):
            raise ValueError("Truncated PNG")
        alpha |= kind == b'tRNS'
        pos += 12 + size
        if kind == b'IEND':
            break
    else:
        raise ValueError("Missing IEND")
    return dict(width=w, height=h, bit_depth=depth, alpha=alpha)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source", type=Path, help="Source ZIP or Flutter root")
    ap.add_argument("--target-version", default="2.1.70")
    ap.add_argument("--extract-assets", type=Path, help="New local directory; never uploads")
    args = ap.parse_args()
    source = args.source.resolve()
    if not source.exists():
        raise SystemExit("Source does not exist")
    archive = None
    if source.is_file():
        archive = zipfile.ZipFile(source)
        entries = archive.infolist()
        names = [i.filename for i in entries if not i.is_dir()]
        if len(names) != len(set(names)):
            raise SystemExit("Duplicate ZIP entries")
        for item in entries:
            p = PurePosixPath(item.filename)
            if p.is_absolute() or ".." in p.parts or "\\" in item.filename or stat.S_ISLNK(item.external_attr >> 16):
                raise SystemExit("Unsafe ZIP entry")
        if sum(i.file_size for i in entries) > 1_000_000_000:
            raise SystemExit("Archive expands beyond local safety limit")
        roots = [n[:-len("pubspec.yaml")] for n in names if n.endswith("pubspec.yaml")]
        roots = [r for r in roots if r+"lib/main.dart" in names and r+"ios/Runner/Info.plist" in names]
        # Ignore nested vendor/example apps; keep only outermost Flutter roots.
        roots = [r for r in roots if not any(other != r and r.startswith(other) for other in roots)]
        if len(roots) != 1:
            raise SystemExit("Expected exactly one Flutter iOS project root")
        root = roots[0]
        files = {n[len(root):] for n in names if n.startswith(root)}
        read = lambda p: archive.read(root+p)
    else:
        files = {p.relative_to(source).as_posix() for p in source.rglob("*") if p.is_file() and not p.is_symlink()}
        read = lambda p: (source/p).read_bytes()
    def content(p):
        return read(p).decode("utf-8", errors="replace") if p in files else ""
    pubspec = content("pubspec.yaml")
    version = re.search(r"(?m)^version:\s*([^\s#]+)", pubspec)
    version = version.group(1) if version else None
    pbx = content("ios/Runner.xcodeproj/project.pbxproj")
    device_families = sorted(set(re.findall(r'TARGETED_DEVICE_FAMILY\s*=\s*([^;]+);', pbx)))
    required = ["pubspec.yaml", "pubspec.lock", "lib/main.dart", "ios/Runner/Info.plist", "ios/Runner.xcodeproj/project.pbxproj"]
    report = {
        "source": source.name, "version": version, "target_version": args.target_version,
        "version_matches": bool(version and version.split("+")[0] == args.target_version),
        "missing_project_files": [p for p in required if p not in files],
        "root_podfile_present": "ios/Podfile" in files,
        "app_privacy_manifests": sorted(p for p in files if p.startswith("ios/") and p.endswith("PrivacyInfo.xcprivacy")),
        "device_family_settings": device_families,
        "bundle_identifiers": sorted(set(re.findall(r"PRODUCT_BUNDLE_IDENTIFIER\s*=\s*([^;]+);", pbx))),
        "root_license_candidates": sorted(p for p in files if "/" not in p and re.match(r"(?i)^(license|copying|notice)(\.|$)", p)),
        "sensitive_path_count": sum(bool(re.search(r"(?i)(^|/)(\.env(?:\.[^/]+)?|[^/]+\.(p12|p8|jks|keystore|mobileprovision|pem|key))$", p)) for p in files),
        "assets": [], "limitations": ["File presence and dimensions only; no build, content, secrets, compliance or rights approval."]
    }
    if source.is_file():
        report["sha256"] = hashlib.sha256(source.read_bytes()).hexdigest()
    phone = {(1179,2556), (1206,2622), (1320,2868)}
    tablet = {(2064,2752), (2048,2732)}
    candidates = sorted(p for p in files if p == "images/icons/icon_1024x1024.png" or p.startswith(("images/iphone_screenshoot/", "images/ipad_screenshoot/", "images/ipad_screenshot/")) and p.lower().endswith(".png"))
    if args.extract_assets:
        args.extract_assets.mkdir(parents=True, exist_ok=False)
    for p in candidates:
        data = read(p)
        try:
            info = png_info(data)
        except ValueError as exc:
            report["assets"].append({"path": p, "error": str(exc)})
            continue
        kind = "icon" if "/icons/" in p else ("ipad" if "/ipad_" in p else "iphone")
        dims = (info["width"], info["height"])
        size_ok = dims == (1024,1024) if kind == "icon" else dims in (tablet if kind=="ipad" else phone) or dims[::-1] in (tablet if kind=="ipad" else phone)
        ok = size_ok and not info["alpha"]
        report["assets"].append(dict(path=p, kind=kind, dimensions_accepted=ok, sha256=hashlib.sha256(data).hexdigest(), **info))
        if ok and args.extract_assets:
            dest = args.extract_assets / kind / PurePosixPath(p).name
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("xb") as f:
                f.write(data)
    if archive:
        archive.close()
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["version_matches"] and not report["missing_project_files"] else 2

if __name__ == "__main__":
    raise SystemExit(main())
