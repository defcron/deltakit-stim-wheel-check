"""Smoke-test the installed Deltakit-Stim wheel without source compilation."""

from importlib.metadata import version
import json
import platform

import deltakit_stim

# A reset followed by a measurement is a deterministic fixture. The detector
# fires only if the measurement differs from the noiseless reference.
circuit = deltakit_stim.Circuit("R 0\nM 0\nDETECTOR rec[-1]")
events = circuit.compile_detector_sampler().sample(shots=16)
assert events.shape == (16, 1), events.shape
assert not events.any(), events
assert circuit.detector_error_model().num_detectors == 1

print(json.dumps({
    "python": platform.python_version(),
    "platform": platform.system(),
    "architecture": platform.machine(),
    "deltakit_stim": version("deltakit-stim"),
    "samples": events.shape[0],
    "detectors": events.shape[1],
    "detection_events": int(events.sum()),
}))
