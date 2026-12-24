# litellm for Android — abi3 wheel (API 24+)

Pure Python **litellm** repacked as an **abi3** wheel for **Android arm64-v8a (API 24+)**. Works on Termux, Pydroid 3, QPython, python-for-android, and any other Android Python 3.8+ runtime.

## What's in this repo

This is **not** a native build. litellm is pure Python, so the wheel is simply repacked from the official PyPI sdist/wheel with **ABI3 tags** and an **Android platform tag**, making it installable on any Android device running CPython 3.8+.

| Wheel | ABI | Platform | Python |
|-------|-----|----------|--------|
| `litellm-1.79.3-cp38-abi3-android_24_arm64_v8a.whl` | abi3 | android_24_arm64_v8a | 3.8, 3.9, 3.10, 3.11, 3.12, 3.13, 3.14 |

## Install

```bash
# Termux
pkg install python
pip install litellm-1.79.3-cp38-abi3-android_24_arm64_v8a.whl

# Pydroid 3 / QPython / python-for-android
pip install litellm-1.79.3-cp38-abi3-android_24_arm64_v8a.whl
```

```python
import litellm
response = litellm.completion(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "Hello from Android!"}]
)
print(response)
```

## Requirements

- Android 7.0+ (API 24)
- arm64 (aarch64)
- CPython 3.8 or newer
- ~10 MB storage

## Building from source

The wheel is built entirely in GitHub Actions — nothing is compiled on your phone:

1. Download litellm sdist from PyPI
2. Repack with `cp3X-abi3-android_24_arm64_v8a` wheel tags
3. Publish as a GitHub Release asset

See `.github/workflows/build.yml` for the CI pipeline.

## License

This repackaging is MIT licensed. litellm itself is MIT licensed (BerriAI). This project is **not affiliated with or endorsed by BerriAI or litellm**.

## Releases

Published at: https://github.com/Kash-KLM-001/litellm-android-abi3/releases