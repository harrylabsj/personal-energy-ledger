#!/usr/bin/env python3
from __future__ import annotations
import argparse, json
from common import read_json, write_json

if __name__ == '__main__':
    p=argparse.ArgumentParser(); p.add_argument('--date', required=True); args=p.parse_args(); entries=[e for e in read_json('energy_entries.json')['entries'] if e['date']==args.date]
    peak=[e['start_time']+'-'+e['end_time'] for e in entries if e['energy_score']>=4]
    low=[e['start_time']+'-'+e['end_time'] for e in entries if e['energy_score']<=2]
    pos=[e['activity_title'] for e in entries if e['energy_delta']=='positive']
    neg=[e['activity_title'] for e in entries if e['energy_delta']=='negative']
    rec={'summary_id':'day_'+args.date,'date':args.date,'peak_periods':peak,'low_periods':low,'top_drainers':neg[:3],'top_rechargers':pos[:3],'sleep_quality_self_report':None,'recommended_adjustments':['把高认知任务放在高能时段']}
    data=read_json('daily_summaries.json'); data['summaries'].append(rec); write_json('daily_summaries.json', data); print(json.dumps(rec, ensure_ascii=False, indent=2))
