"""Shared helpers for the experiment scripts."""
from __future__ import annotations

import csv
import datetime as dt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RESULTS = ROOT / "experiment" / "results"
FINDINGS = ROOT / "skill" / "findings"

# Evidence tier -> weight used in weighted Jaccard (documented in skill/references/methods_definitions.md)
EVIDENCE_WEIGHT = {1: 1.0, 2: 0.6, 3: 0.3}

# entity_type groups used as comparison levels
LEVELS = {
    "target": {"gene", "protein"},
    "pathway": {"pathway", "KE"},
    "enzyme": {"enzyme"},
}


def norm_symbol(s) -> str:
    """Upper-case + strip. Replace with a real HGNC mapping when mixing species/DBs."""
    return str(s).strip().upper()


def log_provenance(script: str, source: str, query: str, n_rows: int, output_file: str,
                   note: str = "", data_dir: Path | str = DATA) -> None:
    path = Path(data_dir) / "provenance_log.csv"
    # Callers pass str(RESULTS / "x.csv"), which on another machine logs that machine's
    # absolute path into a file that ships with the project. Store it repo-relative.
    try:
        output_file = Path(output_file).resolve().relative_to(ROOT).as_posix()
    except (ValueError, OSError):
        pass
    new = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["timestamp", "script", "source", "query", "n_rows", "output_file", "note"])
        w.writerow([dt.datetime.now().isoformat(timespec="seconds"), script, source, query,
                    n_rows, output_file, note])
