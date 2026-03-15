#!/usr/bin/env python3
from __future__ import annotations
import argparse, json
from common import read_json, write_json

if __name__ == '__main__':
    p=argparse.ArgumentParser(); p.add_argument('--source-period', required=True, choices=['daily','weekly']); p.add_argument('--recommendation-text', required=True); p.add_argument('--adopted', default='false'); p.add_argument('--feedback', default=''); args=p.parse_args()
    data=read_json('recommendations.json')
    rec={'rec_id':f"rec_{len(data['recommendations'])+1}",'source_period':args.source_period,'recommendation_text':args.recommendation_text,'adopted':args.adopted.lower()=='true','feedback':args.feedback}
    data['recommendations'].append(rec)
    write_json('recommendations.json', data)
    print(json.dumps(rec, ensure_ascii=False, indent=2))
