"""Summarise a ticket CSV: counts by category, SLA breach %, avg resolution hours.
Usage: python3 analyzer.py tickets.csv
CSV columns: ticket_id,category,priority,resolution_hours,sla_hours
"""
import csv, sys
from collections import Counter, defaultdict

def main(path):
    rows = list(csv.DictReader(open(path, newline="", encoding="utf-8")))
    if not rows:
        print("No tickets found."); return
    by_cat = Counter(r["category"] for r in rows)
    breaches = [r for r in rows if float(r["resolution_hours"]) > float(r["sla_hours"])]
    avg = sum(float(r["resolution_hours"]) for r in rows) / len(rows)
    print(f"Total tickets: {len(rows)}")
    for cat, n in by_cat.most_common():
        print(f"  {cat}: {n}")
    print(f"SLA breaches: {len(breaches)} ({len(breaches)/len(rows)*100:.1f}%)")
    print(f"Avg resolution: {avg:.2f} hours")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "sample_tickets.csv")
