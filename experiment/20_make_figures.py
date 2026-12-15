"""Moved: the figure code now lives in skill/scripts/make_figures.py (single source, reproducible from the skill)."""
import runpy, pathlib
runpy.run_path(str(pathlib.Path(__file__).resolve().parents[1] / "skill" / "scripts" / "make_figures.py"), run_name="__main__")
