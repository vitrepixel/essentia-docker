# Docker images for Essentia

Brain.fm's build of Essentia with TensorFlow: the latest `master`, with examples (command-line feature extractors),
python bindings and vamp plugins. Forked from MTG/essentia-docker.

> https://github.com/orgs/vitrepixel/packages/container/package/essentia

## Versions

Only the `nightly-tensorflow` image is built: the most recent commit on essentia's `master` branch with TensorFlow
support, on Ubuntu 26.04 LTS, for amd64 (Cloud Run) and arm64 (Apple silicon Macs)
([Dockerfile.ubuntu26.04-nightly-tensorflow](nightly/Dockerfile.ubuntu26.04-nightly-tensorflow)). The plain
`nightly` image, the v2.1_beta5 release, Python 2 and TensorFlow 1.15 are not built here.

Alternatively, use any base docker image with Python available and install our
[essentia-tensorflow](https://pypi.org/project/essentia-tensorflow/) python wheel (amd64 only, Python 3.14), e.g.,

    FROM ubuntu:26.04
    RUN apt-get update \
        && apt-get install -y --no-install-recommends python3-pip libatomic1 \
        && rm -rf /var/lib/apt/lists/*
    RUN pip install --no-cache-dir --break-system-packages essentia-tensorflow

The wheel needs `libatomic1`, which the base image lacks. `--break-system-packages` is required because Ubuntu
marks the system Python as externally managed.

### Retention

Each workflow run that publishes keeps only the current `nightly-tensorflow` image, plus the
`nightly-tensorflow-<sha>` tag that points at it. Images older than a day are deleted.

To keep an older image, for a build that pins its digest, give it a tag starting with `keep-`. Cleanup never
deletes a `keep-*` image or its platform images:

    crane tag ghcr.io/vitrepixel/essentia@sha256:<index digest> keep-<name>

When nothing pins the image any more, delete its version on the package's GitHub page.


## Usage examples

### Music extractor
Analyze a file `audio.wav` located in the current directory and write results to the same directory:

    docker run -ti --rm -v `pwd`:/essentia ghcr.io/vitrepixel/essentia:nightly-tensorflow essentia_streaming_extractor_music audio.wav audio.sig


### Essentia in python
Run a python script using Essentia located in the current directory:

    docker run -ti --rm -v `pwd`:/essentia ghcr.io/vitrepixel/essentia:nightly-tensorflow python3 test.py

## Image management

You can rebuild the image and tag it locally using Make:

    make nightly-tensorflow

Images are published only by the `nightly` GitHub Actions workflow.
