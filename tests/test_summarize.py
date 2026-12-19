import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from summarize import read_log, MAX_CHARS


def test_read_log_truncates(tmp_path):
    f = tmp_path / "big.log"
    f.write_text("x" * (MAX_CHARS + 500))
    assert len(read_log(str(f))) == MAX_CHARS


def test_read_log_empty(tmp_path):
    f = tmp_path / "empty.log"
    f.write_text("")
    assert read_log(str(f)) == ""
