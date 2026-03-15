# Data Schema

Default storage root: `~/.energy-ledger/`

## Directory layout

```text
~/.energy-ledger/
├── profile.json
├── energy_entries.json
├── daily_summaries.json
├── weekly_summaries.json
├── recommendations.json
└── reports/
```

## profile.json

```json
{
  "user_id": "user_001",
  "timezone": "Asia/Shanghai",
  "work_style": "remote",
  "usual_sleep_window": "23:30-07:00",
  "known_energy_goals": ["提升专注", "减少下午疲惫"]
}
```

## energy_entries.json

```json
{
  "entries": [
    {
      "entry_id": "entry_001",
      "date": "2026-03-15",
      "start_time": "09:00",
      "end_time": "10:30",
      "activity_title": "深度写作",
      "activity_type": "deep-work",
      "energy_delta": "positive",
      "energy_score": 4,
      "tags": ["专注", "安静"],
      "notes": "上午状态很好"
    }
  ]
}
```

## daily_summaries.json

```json
{
  "summaries": [
    {
      "summary_id": "day_001",
      "date": "2026-03-15",
      "peak_periods": ["09:00-11:00"],
      "low_periods": ["15:00-16:30"],
      "top_drainers": ["碎片沟通"],
      "top_rechargers": ["午后散步"],
      "sleep_quality_self_report": 4,
      "recommended_adjustments": ["把深度任务放在上午"]
    }
  ]
}
```

## weekly_summaries.json

```json
{
  "weekly": [
    {
      "weekly_id": "week_001",
      "week_start_date": "2026-03-09",
      "high_energy_patterns": ["上午更适合深度工作"],
      "low_energy_patterns": ["午饭后易疲惫"],
      "avoidable_drainers": ["无目标刷信息"],
      "effective_rechargers": ["散步", "短休"],
      "schedule_advice": ["重要任务前置"]
    }
  ]
}
```

## recommendations.json

```json
{
  "recommendations": [
    {
      "rec_id": "rec_001",
      "source_period": "weekly",
      "recommendation_text": "周一到周五上午安排高认知任务",
      "adopted": false,
      "feedback": ""
    }
  ]
}
