#!/usr/bin/env python3
from __future__ import annotations
import argparse, json
from common import read_json, write_json

if __name__ == '__main__':
    p=argparse.ArgumentParser(); p.add_argument('--week-start-date', required=True); args=p.parse_args(); daily=read_json('daily_summaries.json')['summaries']
    highs=[]; lows=[]; dr=[]; re=[]
    for d in daily[-7:]: highs+=d.get('peak_periods',[]); lows+=d.get('low_periods',[]); dr+=d.get('top_drainers',[]); re+=d.get('top_rechargers',[])
    rec={'weekly_id':'week_'+args.week_start_date,'week_start_date':args.week_start_date,'high_energy_patterns':highs[:3],'low_energy_patterns':lows[:3],'avoidable_drainers':dr[:3],'effective_rechargers':re[:3],'schedule_advice':['重要任务前置','低谷期安排琐事或恢复']}
    data=read_json('weekly_summaries.json'); data['weekly'].append(rec); write_json('weekly_summaries.json', data); print(json.dumps(rec, ensure_ascii=False, indent=2))
