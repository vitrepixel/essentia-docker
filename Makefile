build: nightly-tensorflow

# Essentia ref for the nightly image. Override with `make nightly-tensorflow ESSENTIA_REF=<sha>` to skip the lookup.
ESSENTIA_REF ?= $(shell git ls-remote https://github.com/MTG/essentia.git refs/heads/master | cut -f1)

nightly-tensorflow:
	@test -n "$(ESSENTIA_REF)" || { echo "ESSENTIA_REF is empty: master lookup failed" >&2; exit 1; }
	docker build --pull -f nightly/Dockerfile.ubuntu26.04-nightly-tensorflow --build-arg ESSENTIA_REF=$(ESSENTIA_REF) . -t ghcr.io/vitrepixel/essentia:nightly-tensorflow

# No push target: local builds are single-arch, and the nightly workflow is the only publisher of the multi-arch tag.

.PHONY: build nightly-tensorflow
