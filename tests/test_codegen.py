from pathlib import Path

import scripts.codegen_polar as codegen


def test_check_detects_stale_output(tmp_path: Path) -> None:
    stale = tmp_path / "models.py"
    stale.write_text("# stale\n", encoding="utf-8")

    assert codegen.check(stale) == 1


def test_check_passes_for_fresh_output(tmp_path: Path) -> None:
    fresh = tmp_path / "models.py"
    codegen.build(fresh)

    assert codegen.check(fresh) == 0
