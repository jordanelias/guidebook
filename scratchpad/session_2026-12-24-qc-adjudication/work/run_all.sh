# Rebuilds the corrections from the canonical database copied to $GUIDEBOOK_DB_PATH; done.json and spot-repairs.jsonl must be absent.
cd "$(dirname "$0")" && for s in issues a1_workplace_rule a2_handbook_and_guide a3_saxon_report a4_run2_small a5_run3 a6_register a7_after; do echo "== $s"; python3 $s.py; done
