#!/usr/bin/env python3
"""Review queue and progress report for responsibility entries.

Read-only. Groups the 28 services into risk-ordered review waves and
reports how many entries in each wave are signed off.

Usage:
  python scripts/review_queue.py               # progress by wave
  python scripts/review_queue.py --wave 1      # entries covered by wave 1
  python scripts/review_queue.py --service s3  # entries for one service
  python scripts/review_queue.py --drafts      # all entries still in draft
  python scripts/review_queue.py --json        # machine-readable progress
"""

import argparse
import collections
import glob
import json
import sys

import yaml

# Wave 0: entries that were already human_reviewed and were reworded by the
# 2026-12-02 attribution audit. They also belong to the wave of their service
# (wave 7); this list is the priority re-confirmation set.
RECONFIRM = [
    ("bedrock", "encryption-at-rest"),
    ("bedrock", "key-management"),
    ("ec2", "authorization-policies"),
    ("ec2", "encryption-in-transit"),
    ("iam", "authorization-policies"),
    ("iam", "traffic-filtering"),
    ("rds", "backup"),
    ("rds", "encryption-at-rest"),
    ("rds", "key-management"),
    ("s3", "authorization-policies"),
    ("s3", "backup"),
    ("s3", "configuration-management"),
    ("s3", "encryption-at-rest"),
    ("s3", "incident-response"),
    ("s3", "key-management"),
    ("s3", "logging"),
    ("s3", "traffic-filtering"),
]

WAVES = {
    1: ("Network and edge", ["vpc", "elb", "route53", "waf", "shield"]),
    2: ("Identity and audit", ["iam-identity-center", "iam-access-analyzer", "cloudtrail", "cloudwatch"]),
    3: ("Storage and data", ["ebs", "efs", "dynamodb", "elasticache"]),
    4: ("Containers and images", ["eks", "ecs", "fargate", "ecr"]),
    5: ("Compute and scaling", ["ec2-auto-scaling", "ec2-spot", "elastic-beanstalk"]),
    6: ("Databases", ["aurora", "aurora-dsql", "aurora-postgresql-limitless"]),
    7: ("Previously reviewed services", ["bedrock", "ec2", "rds", "iam", "s3"]),
}

SERVICE_WAVE = {svc: n for n, (_, services) in WAVES.items() for svc in services}


def load_entries():
    entries = []
    for path in glob.glob("data/services/**/*.yaml", recursive=True):
        with open(path, encoding="utf-8") as f:
            e = yaml.safe_load(f)
        e["_path"] = path.replace("\\", "/")
        entries.append(e)
    entries.sort(key=lambda e: (SERVICE_WAVE.get(e["service"], 99), e["service"], e["control"]))
    return entries


def wave_entries(entries, wave):
    if wave == 0:
        want = set(RECONFIRM)
        return [e for e in entries if (e["service"], e["control"]) in want]
    services = set(WAVES[wave][1])
    return [e for e in entries if e["service"] in services]


def status_counts(entries):
    c = collections.Counter(e["review"]["status"] for e in entries)
    return {"total": len(entries), "human_reviewed": c.get("human_reviewed", 0), "draft": c.get("draft", 0), "stale": c.get("stale", 0)}


def print_entry(e):
    r = e.get("responsibility") or {}
    print(f"  {e['review']['status']:<14} {e['overall']:<11} {e['service']}/{e['control']}")
    if r.get("aws"):
        print(f"      AWS:      {r['aws']}")
    if r.get("customer"):
        print(f"      Customer: {r['customer']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--wave", type=int, choices=sorted(WAVES), help="list entries in a wave")
    parser.add_argument("--service", help="list entries for one service")
    parser.add_argument("--drafts", action="store_true", help="list entries with review.status: draft")
    parser.add_argument("--json", action="store_true", help="emit progress as JSON")
    args = parser.parse_args()

    entries = load_entries()

    if args.wave is not None:
        sel = wave_entries(entries, args.wave)
        title = "Re-confirm audit-changed entries" if args.wave == 0 else WAVES[args.wave][0]
        print(f"Wave {args.wave} - {title} ({len(sel)} entries)")
        for e in sel:
            print_entry(e)
        return 0
    if args.service:
        sel = [e for e in entries if e["service"] == args.service]
        if not sel:
            print(f"no entries for service '{args.service}'", file=sys.stderr)
            return 1
        print(f"{args.service} ({len(sel)} entries)")
        for e in sel:
            print_entry(e)
        return 0
    if args.drafts:
        sel = [e for e in entries if e["review"]["status"] == "draft"]
        print(f"{len(sel)} draft entries")
        for e in sel:
            print_entry(e)
        return 0

    rows = []
    for wave in [0] + list(WAVES):
        sel = wave_entries(entries, wave)
        row = status_counts(sel)
        title = "Re-confirm audit-changed" if wave == 0 else WAVES[wave][0]
        rows.append({"wave": wave, "title": title, **row})

    if args.json:
        print(json.dumps({"waves": rows, "totals": status_counts(entries)}, indent=2))
        return 0

    print(f"{'Wave':<5} {'Theme':<34} {'Entries':>7} {'Reviewed':>8} {'Draft':>6}")
    print("-" * 64)
    for r in rows:
        print(f"{r['wave']:<5} {r['title']:<34} {r['total']:>7} {r['human_reviewed']:>8} {r['draft']:>6}")
        if r["wave"] == 0:
            print("      (also covered by wave 7; confirm these first)")
    t = rows and status_counts(entries)
    print("-" * 64)
    print(f"{'All':<5} {'entries':<34} {t['total']:>7} {t['human_reviewed']:>8} {t['draft']:>6}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
