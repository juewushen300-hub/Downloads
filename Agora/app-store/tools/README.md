# Local release preparation utility
Python 3.9+, standard library only. Reads a source ZIP or a Flutter project folder, generates a JSON inventory of version, iOS project files, privacy manifests, device families, asset dimensions and transparency, SHA-256, license candidates and count of potentially sensitive paths. It does not upload, build, edit the source, expose credential contents, or certify compliance.

From this folder (Windows PowerShell or macOS shell):

```sh
python release_inventory.py ../../../AgoraPublish-master.zip --target-version 2.1.68 --extract-assets ./old-assets
python release_inventory.py "/path/to/AgoraPublish-master" --target-version 2.1.70
```

The first example extracts only original matching PNGs into a new local folder; manually review actual UI and rights before using them. On Windows use `py -3` if Python is installed via the launcher. Exit 2 indicates version mismatch or missing essential project files; exit 0 does NOT certify release readiness. The utility accepts only the explicitly configured Shiptavio PNG sizes; JPEG and other Apple sizes are not evaluated. For final submission use the exact final source and real device screenshots, not the baseline files. No automatic publishing is implemented. Not yet run on the unavailable 2.1.70 project.
