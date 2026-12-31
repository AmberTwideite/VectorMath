import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest


@pytest.mark.skipif(not Path("/bin/bash").is_file(), reason="test.sh requires Bash")
@pytest.mark.parametrize("selection, status", [("passes", 0), ("fails", 1)])
def test_runner_from_another_directory(tmp_path, monkeypatch, selection, status):
    repo = tmp_path / "Vector Math"
    tests = repo / "vecthree" / "tests"
    tests.mkdir(parents=True)
    script = shutil.copy(Path(__file__).resolve().parents[2] / "test.sh", repo)
    (tests / "test_sample.py").write_text(
        "def test_passes(): assert True\n"
        "def test_fails(): assert False\n"
    )

    # Use this test's interpreter for pytest and skip the dependency install.
    python = tmp_path / "python"
    python.write_text(
        '#!/bin/sh\n'
        'if [ "$1 $2" = "-m pip" ]; then exit 0; fi\n'
        'exec "$TEST_PYTHON" "$@"\n'
    )
    python.chmod(0o755)
    monkeypatch.setenv("TEST_PYTHON", sys.executable)
    monkeypatch.setenv("PATH", str(tmp_path), prepend=os.pathsep)
    monkeypatch.delenv("PYTEST_ADDOPTS", raising=False)

    result = subprocess.run(
        [script, "vecthree/tests/test_sample.py", "-k", selection],
        cwd=tmp_path, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30,
    )
    assert result.returncode == status, result.stdout
    assert b"1 deselected" in result.stdout
