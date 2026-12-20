"""
Smoke test: every module imports without side effects.

This test is implemented (not skipped). It imports every Python module in
``src/``, ``scripts/``, and ``dashboard/`` in a fresh interpreter with
sockets disabled and the database path pointed at a temporary file, then
checks that no network call was attempted and no database file appeared.
Keep it passing: import-time work belongs inside functions.
"""

import os
import subprocess
import sys
import textwrap
from pathlib import Path

from src.config import PROJECT_ROOT

_IMPORT_ALL = textwrap.dedent(
    """
    import importlib
    import socket
    from pathlib import Path

    def _blocked(*args, **kwargs):
        raise RuntimeError("network access during import")

    socket.socket.connect = _blocked
    socket.create_connection = _blocked

    root = Path.cwd()
    names = []
    for folder in ("src", "scripts", "dashboard"):
        for path in sorted((root / folder).rglob("*.py")):
            parts = path.relative_to(root).with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            names.append(".".join(parts))
    for name in names:
        importlib.import_module(name)
    print(len(names))
    """
)


def test_all_modules_import_without_side_effects(tmp_path: Path) -> None:
    """Import every module offline; no network, no database file."""
    db_path = tmp_path / "must_not_be_created.db"
    env = {**os.environ, "NBA_DATABASE_PATH": str(db_path)}
    result = subprocess.run(
        [sys.executable, "-c", _IMPORT_ALL],
        cwd=PROJECT_ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert int(result.stdout.strip()) > 50
    assert not db_path.exists()
