#!/usr/bin/env python3
"""
Repack a litellm sdist into an abi3 Android wheel.

Usage:
    python3 tools/repack_abi3.py litellm-1.79.3.tar.gz 1.79.3

Produces:
    dist/litellm-1.79.3-cp38-abi3-android_24_arm64_v8a.whl
"""
import hashlib
import io
import os
import shutil
import sys
import tarfile
import zipfile


def main():
    sdist = sys.argv[1]
    version = sys.argv[2]

    os.makedirs("dist", exist_ok=True)
    work = "unpacked"
    if os.path.exists(work):
        shutil.rmtree(work)
    os.makedirs(work)

    # Extract sdist
    print(f"Extracting {sdist} ...")
    with tarfile.open(sdist, "r:gz") as tf:
        tf.extractall(work)

    # Find the inner source dir
    inner = None
    for name in os.listdir(work):
        full = os.path.join(work, name)
        if os.path.isdir(full) and name.startswith("litellm-"):
            inner = full
            break
    assert inner, "No litellm-* directory found in sdist"
    print(f"Source dir: {inner}")

    # Build the wheel in memory
    out = f"dist/litellm-{version}-cp38-abi3-android_24_arm64_v8a.whl"

    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        # Walk all files in the source dir
        for root, dirs, files in os.walk(inner):
            dirs[:] = [d for d in dirs if d != "__pycache__"]
            for fn in sorted(files):
                if fn.endswith((".pyc", ".pyo")):
                    continue
                fp = os.path.join(root, fn)
                arc = os.path.relpath(fp, inner)
                if arc.startswith("litellm.egg-info/"):
                    continue
                z.write(fp, arc)

        # Write METADATA from PKG-INFO if present
        pkg_info = os.path.join(inner, "PKG-INFO")
        if os.path.isfile(pkg_info):
            meta = open(pkg_info).read()
        else:
            # Generate minimal METADATA
            meta = f"""Metadata-Version: 2.1
Name: litellm
Version: {version}
Summary: Library to easily interface with LLM API providers
License: MIT
Author: BerriAI
Requires-Python: >=3.8
"""
        z.writestr(f"litellm-{version}.dist-info/METADATA", meta)

        # Write WHEEL with abi3 + android tags
        wheel_txt = f"""Wheel-Version: 1.0
Generator: litellm-android-abi3-repack
Root-Is-Purelib: true
Tag: cp38-abi3-android_24_arm64_v8a
Tag: cp39-abi3-android_24_arm64_v8a
Tag: cp310-abi3-android_24_arm64_v8a
Tag: cp311-abi3-android_24_arm64_v8a
Tag: cp312-abi3-android_24_arm64_v8a
Tag: cp313-abi3-android_24_arm64_v8a
Tag: cp314-abi3-android_24_arm64_v8a
"""
        z.writestr(f"litellm-{version}.dist-info/WHEEL", wheel_txt)

        # Write RECORD
        records = []
        for name in z.namelist():
            if name.endswith("RECORD"):
                continue
            data = z.read(name)
            h = hashlib.sha256(data).digest()
            import base64
            digest = "sha256=" + base64.urlsafe_b64encode(h).rstrip(b"=").decode()
            records.append(f"{name},{digest},{len(data)}")
        records.append(f"litellm-{version}.dist-info/RECORD,,")
        z.writestr(f"litellm-{version}.dist-info/RECORD", "\n".join(records) + "\n")

    size = os.path.getsize(out)
    print(f"\nWHEEL: {out} ({size} bytes)")

    # Verify
    with zipfile.ZipFile(out) as z:
        assert z.testzip() is None
        whl = z.read(f"litellm-{version}.dist-info/WHEEL").decode()
        assert "abi3" in whl
        assert "android_24_arm64_v8a" in whl
        print("Wheel verified: valid zip, abi3 tag, android platform tag")


if __name__ == "__main__":
    main()