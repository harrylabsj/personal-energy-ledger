#!/usr/bin/env python3
from __future__ import annotations
import json, os
from pathlib import Path
from datetime import datetime, timezone, timedelta

TZ = timezone(timedelta(hours=8))

def now_iso(): return datetime.now(TZ).replace(microsecond=0).isoformat()

def storage_root() -> Path:
    p = Path(os.environ.get('ENERGY_LEDGER_HOME', '~/.energy-ledger')).expanduser(); p.mkdir(parents=True, exist_ok=True); return p

def ensure_files():
    root = storage_root()
    defaults = {
      'profile.json': {'user_id':'user_001','timezone':'Asia/Shanghai','work_style':'unknown','usual_sleep_window':'','known_energy_goals':[]},
      'energy_entries.json': {'entries': []},
      'daily_summaries.json': {'summaries': []},
      'weekly_summaries.json': {'weekly': []},
      'recommendations.json': {'recommendations': []},
    }
    for name, data in defaults.items():
      path=root/name
      if not path.exists(): path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')

def read_json(name): ensure_files(); return json.loads((storage_root()/name).read_text(encoding='utf-8'))
def write_json(name, data): ensure_files(); (storage_root()/name).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
