import json
import os
import subprocess
import sys

import pytest

REPO = os.path.dirname(os.path.abspath(__file__))
HOOK = os.path.join(REPO, "charter_banner.py")

sys.path.insert(0, REPO)


@pytest.fixture
def state_dir(tmp_path, monkeypatch):
    """Isolated sidecar state dir, standing in for ~/.claude/state/charter."""
    d = tmp_path / "state"
    d.mkdir()
    monkeypatch.setenv("CHARTER_STATE_DIR", str(d))
    return d


def run_hook(payload, state_dir):
    """Run the hook the way the harness does (subprocess + JSON on stdin); return (stdout, returncode)."""
    env = dict(os.environ, CHARTER_STATE_DIR=str(state_dir))
    proc = subprocess.run(
        [sys.executable, HOOK],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
        env=env,
        timeout=10,
    )
    return proc.stdout, proc.returncode
