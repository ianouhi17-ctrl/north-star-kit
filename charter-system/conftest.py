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
    """隔离的 sidecar 状态目录，替代 ~/.claude/state/charter。"""
    d = tmp_path / "state"
    d.mkdir()
    monkeypatch.setenv("CHARTER_STATE_DIR", str(d))
    return d


def run_hook(payload, state_dir):
    """以真实调用方式（子进程 + stdin JSON）跑 hook，返回 (stdout, returncode)。"""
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
