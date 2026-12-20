import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from engine.integrators import euler_step  # noqa: E402


def test_euler_step_constant_slope():
    f = lambda t, y: np.array([2.0])
    assert np.allclose(euler_step(f, 0.0, np.array([1.0]), 0.5), [2.0])


def test_day01_script_runs():
    script = Path(__file__).resolve().parents[1] / "examples" / "day01_falling_euler.py"
    out = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, check=True)
    assert "Error" in out.stdout
