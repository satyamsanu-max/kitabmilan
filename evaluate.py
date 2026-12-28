"""Prints the results table from Evaluation/Results.csv. Usage: python evaluate.py"""
import csv, pathlib
rows = list(csv.DictReader(open(pathlib.Path(__file__).parent / "Evaluation" / "Results.csv", encoding="utf-8")))
clean = [r for r in rows if r["Expected"] == "MATCH"]
bad = [r for r in rows if r["Expected"] != "MATCH"]
rescan = [r for r in rows if r["Expected"] == "RESCAN"]
held = [r for r in rows if r["Layout"] == "C"]
hit = lambda rs, m: sum(r[m] == r["Expected"] for r in rs)
print(f"{'Case':5}{'Expected':10}{'Baseline':10}{'Workflow':10}")
for r in rows:
    print(f"{r['Case']:5}{r['Expected']:10}{r['Baseline']:10}{r['Workflow']:10}")
print()
for name, f, n in [
    ("Correct decisions", lambda m: hit(rows, m), len(rows)),
    ("Problem packets cleared in error", lambda m: sum(r[m] == "MATCH" for r in bad), len(bad)),
    ("Clean packets cleared", lambda m: hit(clean, m), len(clean)),
    ("Correct rescan requests", lambda m: hit(rescan, m), len(rescan)),
    ("Correct on held-out layout C", lambda m: hit(held, m), len(held)),
    ("Execution errors", lambda m: sum(r[m] not in ("MATCH", "REVIEW", "RESCAN") for r in rows), len(rows)),
]:
    print(f"{name:36} baseline {f('Baseline')}/{n}   workflow {f('Workflow')}/{n}")
