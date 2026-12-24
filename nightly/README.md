# Nightly Docker image for Essentia

`Dockerfile.ubuntu26.04-nightly-tensorflow` builds the latest `master` of the essentia repository on Ubuntu 26.04
LTS, with TensorFlow support. It can be updated at any time and is not guaranteed to be stable.

The `nightly` GitHub Actions workflow builds it for amd64 and arm64 every Monday, or on demand from
the Actions tab, and publishes `ghcr.io/<owner>/essentia:nightly-tensorflow` plus a `nightly-tensorflow-<sha>`
tag. It installs the TensorFlow pip wheel (`tensorflow-cpu` on amd64, `tensorflow` on arm64, which has no
CPU-only wheel) and links essentia against the C API inside it, so `import tensorflow` works in the same process.
The image can't use a GPU. Compilers and headers stay in the build stage, and matplotlib isn't installed, so
`essentia.plotting` needs `pip install --break-system-packages matplotlib` first.

`make nightly-tensorflow` builds it with the default TensorFlow version. To change the version, build with
Docker directly; the wheel must exist for the image's Python:

    docker build -f nightly/Dockerfile.ubuntu26.04-nightly-tensorflow \
      --build-arg ESSENTIA_REF=<sha> --build-arg TENSORFLOW_VERSION=<version> .

The workflow runs `test-tensorflow.py`, a MusiCNN prediction, on each arch before publishing.

`make nightly-tensorflow` looks up the current `master` commit and builds it. To build another ref, run
`make nightly-tensorflow ESSENTIA_REF=<sha>`, or pass `--build-arg ESSENTIA_REF=<ref>` to `docker build`.

Pass a commit SHA rather than a branch name. Docker caches the clone layer by the ref string, so
rebuilding with the same branch name can reuse an old commit. Use `--no-cache` if you must build a
branch by name.
