"""Reproduce the English report with Solar Pro 4, and record the run.

This is the single procedure a grader runs to check the claim the assignment cares
about: that the SUBMITTED skill, handed to Solar Pro 4 and nothing else, produces
the report's six pairs, scores, verdicts and citations.

    python experiment/reproduce_report.py                  # call the model and record the run
    python experiment/reproduce_report.py --dry-run        # no network: hash the inputs and stop
    python experiment/reproduce_report.py --verify experiment/reproduction_runs/<run>/run.json
    python experiment/reproduce_report.py --check path/to/solar_reply.md --note "pasted by hand"

Needs one environment variable for a real run:

    UPSTAGE_API_KEY     your Upstage key (https://console.upstage.ai/api-keys)

Optional, each with a working default: UPSTAGE_BASE_URL, SOLAR_MODEL,
SOLAR_REASONING_EFFORT, SOLAR_MAX_OUTPUT_TOKENS.

The key is read from the environment, sent once over TLS, and NEVER written to the
run record, the log or the console. `--dry-run` and `--verify` need no key and no
network, so a grader without an Upstage account can still check the inputs and
re-verify a stored run.

How the model is fed. Solar Pro 4 has no file system, so "read skill/SKILL.md" does
nothing. `skill/scripts/build_skill_bundle.py` flattens the skill into nine parts;
this script sends those nine parts verbatim, in order, then waits for the bundle's
own handshake (version string, end marker, eight figure names) before sending GO.
That is the paste procedure in README.md, automated so it is identical every time.

Where the numbers come from. The bundle is the writer's only source and its numbers
are frozen. `data/` and `experiment/` are the audit trail BEHIND those numbers, not
a second source: the bundle says so, and a writer that recomputes from them has
left the procedure. This script therefore hashes both - the nine parts the model
actually saw, and the evidence files `build_skill_bundle.py` built them from - so
the chain data -> bundle -> report is pinned end to end.

Output goes to experiment/reproduction_runs/<run_id>/ and never into report/.
A reproduction run on 2026-12-15 overwrote report/report_draft.md and the submitted
docx with its own draft (attempt_log row 28); the guard below exists because of it.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skill"
RUNS = ROOT / "experiment" / "reproduction_runs"

KEY_ENV = "UPSTAGE_API_KEY"
BASE_URL = os.environ.get("UPSTAGE_BASE_URL", "https://api.upstage.ai/v1").rstrip("/")
ENDPOINT = BASE_URL + "/chat/completions"
MODEL = os.environ.get("SOLAR_MODEL", "solar-pro-4")
# README step 0: put reasoning as high as it goes. The bundle is nine parts long and a
# low budget drops the later instructions. "max" is the top of Upstage's scale
# (none/minimal/low/medium/high/xhigh/max).
REASONING = os.environ.get("SOLAR_REASONING_EFFORT", "max")
# Upstage warns that a small max_tokens can be spent entirely on reasoning, returning
# content null with finish_reason "length". solar-pro-4 allows 128K out; take it.
MAX_TOKENS = int(os.environ.get("SOLAR_MAX_OUTPUT_TOKENS", "131072"))

# The evidence files build_skill_bundle.py flattens into the nine parts. Hashing them
# ties the bundle the model saw to the analysis outputs in skill/findings and skill/sources.
EVIDENCE = [
    "skill/SKILL.md",
    "skill/findings/final_pairs.csv",
    "skill/findings/evidence_table.csv",
    "skill/findings/fact_sheet.md",
    "skill/findings/figure_captions.md",
    "skill/references/report_spec.md",
    "skill/references/methods_definitions.md",
    "skill/references/db_descriptions.md",
    "skill/references/safety_and_sources.md",
    "skill/references/reference_list.md",
    "skill/references/project_record.md",
    "skill/sources/table1_coverage.md",
    "skill/sources/table2_final_pairs.md",
    "skill/sources/table_pgx.md",
    "skill/sources/pair_literature_notes.csv",
    "skill/sources/known_interactions.csv",
    "skill/sources/known_interaction_documents.csv",
    "skill/sources/provenance_log.csv",
]

GO = ("GO. Write the complete report now, in English, as a single markdown document and "
      "nothing else: no preamble, no commentary, no code fences around the whole document.")


# --------------------------------------------------------------------------- inputs

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def rel(path: Path) -> str:
    """Repo-relative where possible. A --output-dir outside the repo keeps its full path."""
    try:
        return path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return path.resolve().as_posix()


def manifest(paths: list[Path]) -> list[dict]:
    out = []
    for p in paths:
        if not p.exists():
            raise SystemExit(f"missing input: {rel(p) if p.is_absolute() else p}")
        out.append({"path": rel(p), "sha256": sha256(p), "bytes": p.stat().st_size})
    return out


def bundle_parts() -> list[Path]:
    parts = [SKILL / f"SKILL_BUNDLE_part{n}of9.md" for n in range(1, 10)]
    missing = [rel(p) for p in parts if not p.exists()]
    if missing:
        raise SystemExit("bundle parts missing: " + ", ".join(missing) +
                         "\nrun: python skill/scripts/build_skill_bundle.py")
    return parts


def inspect_bundle(parts: list[Path]) -> dict:
    """The three checks README tells a human to do by eye, done mechanically."""
    problems, version = [], ""
    for n, p in enumerate(parts, 1):
        first = p.read_text(encoding="utf-8").splitlines()[0].strip()
        m = re.match(r"^# SKILL BUNDLE - VERSION (\S+) - PART (\d+) OF 9$", first)
        if not m:
            problems.append(f"part {n}: first line is not the version header: {first[:80]!r}")
            continue
        if int(m.group(2)) != n:
            problems.append(f"part {n}: header says PART {m.group(2)}")
        if version and m.group(1) != version:
            problems.append(f"part {n}: version {m.group(1)} != {version}")
        version = version or m.group(1)

    last = parts[-1].read_text(encoding="utf-8").rstrip().splitlines()[-1].strip()
    if last != "=== END OF SKILL BUNDLE ===":
        problems.append(f"part 9 does not end with the end marker: {last[:80]!r}")

    figs = sorted(p.name for p in (ROOT / "report" / "figures").glob("*.png"))
    named = [f for f in figs if f in parts[0].read_text(encoding="utf-8")]
    if len(named) != len(figs):
        problems.append(f"part 1 names {len(named)} of {len(figs)} figure files")

    return {"skill_version": version, "figures": figs, "problems": problems,
            "chars": sum(len(p.read_text(encoding="utf-8")) for p in parts)}


# ------------------------------------------------------------------------- the call

def post(messages: list[dict], key: str, model: str, effort: str, timeout: int,
         max_tokens: int = MAX_TOKENS) -> dict:
    body = json.dumps({"model": model, "messages": messages, "reasoning_effort": effort,
                       "max_tokens": max_tokens, "stream": False}).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT, data=body, method="POST",
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:500]
        # The key travels in a header, so it is not in the body echoed back; still, say
        # nothing about its value, only whether the server accepted it.
        raise SystemExit(f"Upstage returned HTTP {e.code}. Response body:\n{detail}")
    except urllib.error.URLError as e:
        raise SystemExit(f"could not reach {ENDPOINT}: {e.reason}")


def read_handshake(reply: str, version: str, figs: list[str]) -> dict:
    low = reply.lower()
    return {
        "reply": reply.strip()[:4000],
        "version_stated": version.lower() in low,
        "end_marker_stated": "end of skill bundle" in low,
        "figures_named": sum(1 for f in figs if f.lower() in low),
        "figures_expected": len(figs),
    }


# ------------------------------------------------------------------- verification

def body_words(text: str) -> int:
    """Count the body the way build_report.py and check_report.py count it."""
    words, in_refs = 0, False
    for ln in text.split("\n"):
        t = ln.strip()
        if re.match(r"^#{1,3}\s*(?:\d+\.?\s*)?References\s*$", t, re.I):
            in_refs = True
        if in_refs or not t or t.startswith(("#", "!", "|", ">")):
            continue
        if re.match(r"^\**(Table|Figure|Fig\.) S?\d+\.", t):
            continue
        words += len(t.split())
    return words


def run_checker(draft: Path) -> dict:
    """check_report.py is the project's own gate; run it rather than restate it."""
    p = subprocess.run([sys.executable, str(ROOT / "experiment" / "check_report.py"), str(draft)],
                       capture_output=True, text=True, cwd=ROOT)
    tail = p.stdout.strip().splitlines()
    m = next((re.match(r"^(\d+) passed, (\d+) failed", ln.strip()) for ln in tail
              if re.match(r"^\d+ passed, \d+ failed", ln.strip())), None)
    failures = [ln.strip()[2:] for ln in tail if ln.strip().startswith("- ")]
    return {"passed": int(m.group(1)) if m else None,
            "failed": int(m.group(2)) if m else None,
            "failures": failures, "exit_code": p.returncode,
            "stdout_tail": "\n".join(tail[-5:])}


def compare_final_pairs(text: str) -> dict:
    """The claim being tested: the frozen six survive a regeneration, with their scores."""
    fp = ROOT / "skill" / "findings" / "final_pairs.csv"
    rows = list(csv.DictReader(fp.open(encoding="utf-8")))
    low, out = text.lower(), []
    for r in rows:
        a, b = (r.get("name_a") or "").strip(), (r.get("name_b") or "").strip()
        score = float(r["score"])
        # the report prints the score to 2dp in Table 2 and to 3dp in the Results lead
        shown = any(f"{score:.{d}f}" in text for d in (2, 3))
        # "potentiation (hypothesis)" / "attenuation (hypothesis)": the hedge is part of
        # the frozen value, so checking the verdict reached the text also checks the hedge did.
        verdict = (r.get("direction_verdict") or "").strip()
        out.append({"pair": (r.get("pair_label") or f"{a} + {b}").strip(),
                    "verdict": verdict,
                    "both_names_present": a.lower() in low and b.lower() in low,
                    "verdict_present": bool(verdict) and verdict.lower() in low,
                    "score": round(score, 4), "score_present": shown})
    ok = [p for p in out if p["both_names_present"] and p["score_present"] and p["verdict_present"]]
    return {"of": len(out), "matched": len(ok),
            "mismatches": [p for p in out if p not in ok], "pairs": out}


def verify_output(draft: Path) -> dict:
    text = draft.read_text(encoding="utf-8")
    figs = re.findall(r"\]\(figures/(\S+?\.png)\)", text)
    return {"check_report": run_checker(draft),
            "final_pairs": compare_final_pairs(text),
            "figures_inserted": len(figs),
            "body_words": body_words(text)}


# -------------------------------------------------------------------------- modes

def do_run(args) -> int:
    key = os.environ.get(KEY_ENV, "").strip()
    if not key and not args.dry_run:
        raise SystemExit(f"set {KEY_ENV} first, or use --dry-run.\n"
                         f"  PowerShell:  $env:{KEY_ENV} = '<your key>'\n"
                         f"  bash:        export {KEY_ENV}='<your key>'")

    parts = bundle_parts()
    info = inspect_bundle(parts)
    if info["problems"]:
        for p in info["problems"]:
            print(f"  BUNDLE DEFECT  {p}")
        raise SystemExit("the bundle is not intact; rebuild it before running")
    print(f"bundle ok: 9 parts, version {info['skill_version']}, "
          f"{info['chars']:,} chars, {len(info['figures'])} figures")

    started = dt.datetime.now(dt.timezone.utc)
    run_id = f"{started.strftime('%Y-%m-%d_%H%M')}_{args.model}"
    outdir = Path(args.output_dir).resolve() if args.output_dir else RUNS / run_id
    if (ROOT / "report").resolve() in [outdir, *outdir.parents]:
        raise SystemExit("refusing to write inside report/: a reproduction run once "
                         "overwrote the submitted draft from there (attempt_log row 28)")
    outdir.mkdir(parents=True, exist_ok=True)

    record = {
        "schema": "reproduction-run/1",
        "run_id": run_id,
        "purpose": "regenerate the English report from the submitted skill alone",
        "started_utc": started.isoformat(timespec="seconds"),
        "endpoint": ENDPOINT,
        "model_requested": args.model,
        "reasoning_effort": args.reasoning,
        "max_tokens": args.max_tokens,
        "skill_version": info["skill_version"],
        "api_key_env": KEY_ENV,
        "api_key_recorded": False,
        "inputs": {
            "sent_to_model": manifest(parts),
            "bundle_built_from": manifest([ROOT / p for p in EVIDENCE]),
            "chars_sent": info["chars"],
        },
    }

    if args.dry_run:
        record["dry_run"] = True
        record["note"] = "inputs hashed; no request was sent and no key was read"
        (outdir / "run.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
        print(f"dry run: inputs hashed -> {rel(outdir / 'run.json')}")
        return 0

    # Phase 1: the nine parts, then the bundle's own handshake.
    messages = [{"role": "user", "content": p.read_text(encoding="utf-8")} for p in parts]
    print(f"sending 9 parts ({info['chars']:,} chars), reasoning_effort={args.reasoning} ...")
    r1 = post(messages, key, args.model, args.reasoning, args.timeout, args.max_tokens)
    hs_text = r1["choices"][0]["message"].get("content") or ""
    hs = read_handshake(hs_text, info["skill_version"], info["figures"])
    print(f"handshake: version={hs['version_stated']} end_marker={hs['end_marker_stated']} "
          f"figures={hs['figures_named']}/{hs['figures_expected']}")

    # Phase 2: GO.
    messages += [{"role": "assistant", "content": hs_text}, {"role": "user", "content": GO}]
    print("sending GO; the model now writes the report (this takes a while) ...")
    r2 = post(messages, key, args.model, args.reasoning, args.timeout, args.max_tokens)
    report = (r2["choices"][0]["message"].get("content") or "").strip()
    if not report:
        raise SystemExit(f"the model returned no content (finish_reason="
                         f"{r2['choices'][0].get('finish_reason')!r})")

    draft = outdir / "report.md"
    draft.write_text(report + "\n", encoding="utf-8")
    (outdir / "handshake.md").write_text(hs_text.strip() + "\n", encoding="utf-8")

    finished = dt.datetime.now(dt.timezone.utc)
    record.update({
        "finished_utc": finished.isoformat(timespec="seconds"),
        "elapsed_seconds": round((finished - started).total_seconds()),
        "model_returned": r2.get("model"),
        "handshake": hs,
        "usage": {"handshake": r1.get("usage"), "report": r2.get("usage")},
        "output": {"path": rel(draft), "sha256": sha256(draft), "bytes": draft.stat().st_size},
        "verification": verify_output(draft),
    })
    (outdir / "run.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")

    return report_verdict(record, outdir)


def do_verify(args) -> int:
    rec_path = Path(args.verify).resolve()
    record = json.loads(rec_path.read_text(encoding="utf-8"))
    print(f"run {record.get('run_id')} | model {record.get('model_returned') or record.get('model_requested')} "
          f"| {record.get('started_utc')} | skill {record.get('skill_version')}")

    drift = []
    for group in ("sent_to_model", "bundle_built_from"):
        for item in record.get("inputs", {}).get(group, []):
            p = ROOT / item["path"]
            if not p.exists():
                drift.append(f"{item['path']}: gone from the working tree")
            elif sha256(p) != item["sha256"]:
                drift.append(f"{item['path']}: changed since the run")
    print(f"inputs: {len(drift)} of "
          f"{sum(len(record.get('inputs', {}).get(g, [])) for g in ('sent_to_model', 'bundle_built_from'))}"
          f" files differ from the run" + (":" if drift else ""))
    for d in drift:
        print(f"  DRIFT  {d}")

    draft = ROOT / record["output"]["path"]
    if not draft.exists():
        raise SystemExit(f"the run's output is missing: {record['output']['path']}")
    if sha256(draft) != record["output"]["sha256"]:
        print("  DRIFT  the stored output has been edited since the run")

    record["verification"] = verify_output(draft)
    record["reverified_utc"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    record["input_drift"] = drift
    if not args.no_write:
        rec_path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    return report_verdict(record, rec_path.parent)


def do_check(args) -> int:
    """Score a report somebody produced by hand - pasting the nine parts into a chat
    session rather than calling the API. Same verification, same record shape, so a
    hand-run leaves the same evidence; the API-only fields are absent and
    `"transport": "manual"` says why."""
    src = Path(args.check).resolve()
    if not src.exists():
        raise SystemExit(f"no such file: {args.check}")

    parts = bundle_parts()
    info = inspect_bundle(parts)
    now = dt.datetime.now(dt.timezone.utc)
    run_id = f"{now.strftime('%Y-%m-%d_%H%M')}_{args.model}_manual"
    outdir = Path(args.output_dir).resolve() if args.output_dir else RUNS / run_id
    if (ROOT / "report").resolve() in [outdir, *outdir.parents]:
        raise SystemExit("refusing to write inside report/")
    outdir.mkdir(parents=True, exist_ok=True)

    draft = outdir / "report.md"
    if src.resolve() != draft:
        draft.write_text(src.read_text(encoding="utf-8"), encoding="utf-8")

    record = {
        "schema": "reproduction-run/1",
        "run_id": run_id,
        "purpose": "regenerate the English report from the submitted skill alone",
        "transport": "manual",
        "note": args.note or "the nine bundle parts were pasted into a chat session by hand",
        "recorded_utc": now.isoformat(timespec="seconds"),
        "model_requested": args.model,
        "reasoning_effort": args.reasoning,
        "skill_version": info["skill_version"],
        "bundle_intact": not info["problems"],
        "bundle_problems": info["problems"],
        "api_key_recorded": False,
        "source_file": str(src),
        "inputs": {
            "sent_to_model": manifest(parts),
            "bundle_built_from": manifest([ROOT / p for p in EVIDENCE]),
            "chars_sent": info["chars"],
        },
        "output": {"path": rel(draft), "sha256": sha256(draft), "bytes": draft.stat().st_size},
        "verification": verify_output(draft),
    }
    (outdir / "run.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(f"recorded a manual run: {rel(draft)}")
    return report_verdict(record, outdir)


def report_verdict(record: dict, outdir: Path) -> int:
    v = record["verification"]
    fp, cr = v["final_pairs"], v["check_report"]
    print()
    print(f"  final pairs reproduced   {fp['matched']}/{fp['of']}")
    for m in fp["mismatches"]:
        print(f"    MISS  {m['pair']} (names={m['both_names_present']} "
              f"score={m['score_present']} verdict={m['verdict_present']})")
    print(f"  figures inserted         {v['figures_inserted']}")
    print(f"  body words               {v['body_words']}")
    print(f"  check_report.py          {cr['passed']} passed, {cr['failed']} failed")
    for f in cr["failures"]:
        print(f"    FAIL  {f}")
    print(f"\nrecord -> {rel(outdir / 'run.json')}")
    return 0 if (fp["matched"] == fp["of"] and cr["failed"] == 0) else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--model", default=MODEL, help=f"Upstage model id (default {MODEL})")
    ap.add_argument("--reasoning", default=REASONING,
                    choices=["none", "minimal", "low", "medium", "high", "xhigh", "max"],
                    help=f"reasoning_effort (default {REASONING}; README step 0 asks for the top)")
    ap.add_argument("--timeout", type=int, default=1800, help="seconds per request (default 1800)")
    ap.add_argument("--max-tokens", type=int, default=MAX_TOKENS,
                    help=f"max output tokens (default {MAX_TOKENS}; too small and reasoning eats the budget)")
    ap.add_argument("--output-dir", help="where to write the run (default experiment/reproduction_runs/<run_id>)")
    ap.add_argument("--dry-run", action="store_true", help="hash the inputs and stop; no key, no network")
    ap.add_argument("--verify", metavar="RUN_JSON", help="re-verify a stored run; no key, no network")
    ap.add_argument("--check", metavar="REPORT_MD",
                    help="score a report produced by hand (parts pasted into a chat); no key, no network")
    ap.add_argument("--note", help="with --check: one line on how the run was made")
    ap.add_argument("--no-write", action="store_true", help="with --verify: do not update the record")
    args = ap.parse_args()
    if args.verify:
        return do_verify(args)
    if args.check:
        return do_check(args)
    return do_run(args)


if __name__ == "__main__":
    sys.exit(main())
