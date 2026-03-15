#!/usr/bin/env python3
from __future__ import annotations
import argparse, json
from common import read_json, write_json

if __name__ == '__main__':
    p=argparse.ArgumentParser(); p.add_argument('--work-style'); p.add_argument('--usual-sleep-window'); p.add_argument('--known-energy-goals', nargs='*'); args=p.parse_args(); data=read_json('profile.json')
    for k,v in {'work_style':args.work_style,'usual_sleep_window':args.usual_sleep_window,'known_energy_goals':args.known_energy_goals}.items():
        if v is not None: data[k]=v
    write_json('profile.json', data); print(json.dumps(data, ensure_ascii=False, indent=2))
