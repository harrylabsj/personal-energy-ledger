#!/usr/bin/env python3
from __future__ import annotations
import argparse, json
from common import read_json, write_json

if __name__ == '__main__':
    p=argparse.ArgumentParser(); p.add_argument('--date', required=True); p.add_argument('--start-time', required=True); p.add_argument('--end-time', required=True); p.add_argument('--activity-title', required=True); p.add_argument('--activity-type', required=True); p.add_argument('--energy-delta', required=True); p.add_argument('--energy-score', type=int, required=True); p.add_argument('--tags', nargs='*', default=[]); p.add_argument('--notes', default=''); args=p.parse_args(); data=read_json('energy_entries.json')
    rec={'entry_id':f"entry_{args.date}_{args.start_time.replace(':','')}",'date':args.date,'start_time':args.start_time,'end_time':args.end_time,'activity_title':args.activity_title,'activity_type':args.activity_type,'energy_delta':args.energy_delta,'energy_score':args.energy_score,'tags':args.tags,'notes':args.notes}; data['entries'].append(rec); write_json('energy_entries.json', data); print(json.dumps(rec, ensure_ascii=False, indent=2))
