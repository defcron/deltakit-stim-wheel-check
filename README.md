# Deltakit-Stim wheel smoke test

The check installs the published Deltakit-Stim wheel into a clean environment.
It imports the native binding, samples a noiseless circuit, and confirms one
expected detector in the generated error model.

Run with uv and a compatible wheel for your operating system and architecture.

```sh
for py in 3.11 3.12 3.13 3.14 3.15; do
  uv run --isolated --no-build --python "$py" --with 'deltakit-stim==0.2.7' \
    python check-wheel.py || exit
done
```

Verified on Apple silicon macOS for all five Python versions. On December 1,
2026, the published wheels also passed on Linux x86-64 in emulated Debian-slim
containers on Apple silicon. Each run sampled 16 shots, reported one detector,
and produced zero detection events.

| Platform | Verified CPython versions |
| --- | --- |
| Linux x86-64 | 3.11.18, 3.12.16, 3.13.18, 3.14.10, 3.15.2 |

To repeat the Linux check from this directory with Docker:

```sh
for py in 3.11 3.12 3.13 3.14 3.15; do
  docker run --rm --platform linux/amd64 -v "$PWD:/work:ro" -w /work \
    "python:$py-slim" sh -ec \
    'python -m pip install --only-binary=:all: deltakit-stim==0.2.7 && python check-wheel.py' \
    || exit
done
```

The smoke test covers the installed wheel and its dependencies. The
[upstream issue](https://github.com/Deltakit/deltakit-stim/issues/52) asks
for broader coverage in the source CI workflow.

Contact [Jeremy Carter](mailto:jeremy@jeremycarter.ca).
