# Docker images for Essentia

We provide docker images for the latest version of Essentia, which contain examples (command-line feature extractors), python bindings and vamp plugins.

> https://github.com/MTG/essentia/pkgs/container/essentia

## Versions

Only nightly images are built and published. Images for the v2.1_beta5 release, Python 2 and TensorFlow 1.15
are no longer built here.

### Git Nightly
The `nightly` tag is built from the most recent commit on the `master` branch of essentia, on Ubuntu 26.04 LTS,
for amd64 and arm64 ([Dockerfile.ubuntu26.04-nightly](nightly/Dockerfile.ubuntu26.04-nightly)).

### Tensorflow support

The `nightly-tensorflow` tag is the nightly image with TensorFlow support, for amd64 and arm64
([Dockerfile.ubuntu26.04-nightly-tensorflow](nightly/Dockerfile.ubuntu26.04-nightly-tensorflow)).

Alternatively, use any base docker image with Python available and install our
[essentia-tensorflow](https://pypi.org/project/essentia-tensorflow/) python wheel (amd64 only), e.g.,

    FROM ubuntu:22.10
    RUN pip install --no-cache-dir essentia-tensorflow

### Retention

Each workflow run that publishes keeps only the current `nightly` and `nightly-tensorflow` images, plus the `nightly-<sha>` and
`nightly-tensorflow-<sha>` tags that point at them. Images older than a day are deleted.

To keep an older image, for a build that pins its digest, give it a tag starting with `keep-`. Cleanup never
deletes a `keep-*` image or its platform images:

    crane tag ghcr.io/vitrepixel/essentia@sha256:<index digest> keep-<name>

When nothing pins the image any more, delete its version on the package's GitHub page.


## Usage examples

### Music extractor
Analyze a file `audio.wav` located in the current directory and write results to the same directory:

    docker run -ti --rm -v `pwd`:/essentia ghcr.io/mtg/essentia:nightly essentia_streaming_extractor_music audio.wav audio.sig


### Essentia in python
Run a python script using Essentia located in the current directory:

    docker run -ti --rm -v `pwd`:/essentia ghcr.io/mtg/essentia:nightly python3 test.py

## Image management

You can rebuild an image and tag it locally using Make:

    make nightly
    make nightly-tensorflow
    make build # to build both images

Images are published only by the `nightly` GitHub Actions workflow.
