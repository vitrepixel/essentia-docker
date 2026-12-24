# Smoke test for the nightly-tensorflow image: runs a real model through essentia's TensorFlow bindings, then an MP3
# through the command-line extractor, and loads the vamp plugin.
# Usage: docker run --rm -v "$PWD:/t" <image> python3 /t/nightly/test-tensorflow.py /t/msd-musicnn-1.pb
# Model: https://essentia.upf.edu/models/autotagging/msd/msd-musicnn-1.pb
import ctypes
import os
import subprocess
import sys

import numpy as np
import tensorflow as tf  # imported first to catch symbol clashes with essentia's TF link
import essentia.standard as es

audio = np.random.default_rng(0).uniform(-1, 1, 16000 * 10).astype(np.float32)
pred = es.TensorflowPredictMusiCNN(graphFilename=sys.argv[1])(audio)

assert pred.ndim == 2 and pred.shape[0] > 0 and pred.shape[1] == 50, pred.shape  # msd-musicnn has 50 tags
assert np.isfinite(pred).all() and ((pred >= 0) & (pred <= 1)).all(), "predictions outside [0, 1]"
print(f"ok: tensorflow {tf.__version__}, predictions {pred.shape}")

music = np.random.default_rng(0).uniform(-0.5, 0.5, 44100 * 10).astype(np.float32)
es.MonoWriter(filename="/tmp/test.mp3", format="mp3")(music)
subprocess.run(["essentia_streaming_extractor_music", "/tmp/test.mp3", "/tmp/test.sig"], check=True, stdout=subprocess.DEVNULL)
assert os.path.getsize("/tmp/test.sig") > 0, "the extractor wrote nothing"
ctypes.CDLL("/usr/local/lib/vamp/libvamp_essentia.so")
print("ok: command-line extractor on an MP3, vamp plugin loads")
