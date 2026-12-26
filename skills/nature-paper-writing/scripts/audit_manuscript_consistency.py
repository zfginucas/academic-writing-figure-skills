#!/usr/bin/env python3
"""Generic Automated Manuscript & SI Consistency, Terminology, and LaTeX Log Auditor.

Usage:
    python audit_manuscript_consistency.py --config audit_config.json [--out audit_report.json]

Example audit_config.json:
{
  "tex_files": {
    "main": "Main.tex",
    "si": "SI.tex"
  },
  "log_files": ["Main.log", "SI.log"],
  "max_overfull_pt": 10.0,
  "forbidden_patterns": [
    {"name": "no_legacy_bare", "regex": "\\bBare\\b", "ignore_case": true},
    {"name": "no_unverified_all4", "regex": "#1\\s+across\\s+all\\s+four", "ignore_case": true}
  ],
  "required_patterns": [
    {"name": "has_unified_name", "target": "main", "regex": "General-Purpose Agent"}
  ],
  "json_number_checks": [
    {
      "name": "primary_score_main",
      "json_path": "results/summary.json",
      "key_path": "aggregate.proposed.score",
      "decimals": 4,
      "target": "main"
    }
  ]
}
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
from typing import Any


def resolve_key_path(data: Any, key_path: str) -> Any:
    cur = data
    for part in key_path.split("."):
        if isinstance(cur, list):
            cur = cur[int(part)]
        elif isinstance(cur, dict):
            cur = cur[part]
        else:
            raise KeyError(f"Cannot traverse '{part}' in {type(cur).__name__}")
    return cur


def run_audit(cfg_path: pathlib.Path, out_path: pathlib.Path | None = None) -> int:
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    base_dir = cfg_path.resolve().parent

    texts: dict[str, str] = {}
    for alias, rel in cfg.get("tex_files", {}).items():
        p = (base_dir / rel).resolve()
        texts[alias] = p.read_text(encoding="utf-8")
    texts["both"] = "\n".join(texts.values())

    checks: list[dict[str, Any]] = []

    def add_check(cat: str, name: str, passed: bool, detail: str) -> None:
        checks.append({"category": cat, "name": name, "passed": bool(passed), "detail": detail})

    # 1. Forbidden patterns across all TeX files
    for pat_spec in cfg.get("forbidden_patterns", []):
        flags = re.IGNORECASE if pat_spec.get("ignore_case", True) else 0
        for alias, txt in texts.items():
            if alias == "both":
                continue
            hits = re.findall(pat_spec["regex"], txt, flags=flags)
            add_check("forbidden", f"{pat_spec['name']}__{alias}", len(hits) == 0, f"hits={hits[:5]}")

    # 2. Required patterns
    for req in cfg.get("required_patterns", []):
        target = req.get("target", "main")
        flags = re.IGNORECASE if req.get("ignore_case", False) else 0
        ok = bool(re.search(req["regex"], texts[target], flags=flags))
        add_check("required", req["name"], ok, "present" if ok else f"MISSING in {target}")

    # 3. Exact JSON-to-LaTeX numeric parity
    json_cache: dict[pathlib.Path, Any] = {}
    for spec in cfg.get("json_number_checks", []):
        jp = (base_dir / spec["json_path"]).resolve()
        if jp not in json_cache:
            json_cache[jp] = json.loads(jp.read_text(encoding="utf-8"))
        val = float(resolve_key_path(json_cache[jp], spec["key_path"]))
        nd = int(spec.get("decimals", 4))
        expected = f"{val:.{nd}f}"
        target = spec.get("target", "both")
        ok = expected in texts[target]
        add_check("json_parity", spec["name"], ok, f"expected={expected} ({'FOUND' if ok else 'MISSING'} in {target})")

    # 4. LaTeX log cleanliness check
    max_ov = float(cfg.get("max_overfull_pt", 10.0))
    for lg_rel in cfg.get("log_files", []):
        lp = (base_dir / lg_rel).resolve()
        if not lp.exists():
            add_check("latex_log", f"exists__{lp.name}", False, "log file not found")
            continue
        ltxt = lp.read_text(encoding="utf-8", errors="ignore")
        errs = [ln for ln in ltxt.splitlines() if ln.startswith("!")]
        undef = [ln for ln in ltxt.splitlines() if "Undefined" in ln or "There were undefined" in ln]
        overfull = []
        for ln in ltxt.splitlines():
            m = re.search(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", ln)
            if m and float(m.group(1)) > max_ov:
                overfull.append(ln)
        add_check("latex_log", f"zero_errors__{lp.name}", len(errs) == 0, f"n_errors={len(errs)}")
        add_check("latex_log", f"zero_undef__{lp.name}", len(undef) == 0, f"n_undef={len(undef)}")
        add_check("latex_log", f"zero_overfull__{lp.name}", len(overfull) == 0, f"n_overfull={len(overfull)}")

    failed = [c for c in checks if not c["passed"]]
    report = {
        "n_total": len(checks),
        "n_passed": len(checks) - len(failed),
        "n_failed": len(failed),
        "all_passed": len(failed) == 0,
        "failed_checks": failed,
        "checks": checks,
    }
    if out_path is not None:
        out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(f"[AUDIT] {report['n_passed']}/{report['n_total']} checks PASSED (failed={report['n_failed']})")
    for f in failed:
        print(f"  [FAIL] {f['category']}::{f['name']} -> {f['detail']}")
    return 0 if report["all_passed"] else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Automated LaTeX/JSON manuscript consistency auditor.")
    parser.add_argument("--config", required=True, type=pathlib.Path, help="Path to audit_config.json")
    parser.add_argument("--out", default=None, type=pathlib.Path, help="Optional JSON report output path")
    args = parser.parse_args()
    return run_audit(args.config, args.out)


if __name__ == "__main__":
    raise SystemExit(main())
