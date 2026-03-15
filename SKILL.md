---
name: personal-energy-ledger
description: Track daily energy patterns, identify what drains or restores energy, and turn those observations into practical scheduling and recovery suggestions. Use when the user wants to log how they feel, review energy ups and downs, understand why they feel depleted, or better match tasks to high- and low-energy periods. Provides self-observation support, not medical diagnosis.
---

# Personal Energy Ledger

## Overview

Use this skill to create a lightweight, repeatable energy ledger: record how different activities affect energy, summarize peaks and lows, and produce scheduling advice that fits the user’s real rhythm. Help the user reduce avoidable drain before asking for more discipline.

## Workflow

### 1. Clarify the problem
Ask for only the essentials first:
- is the main issue fatigue, low efficiency, emotional drain, or poor task matching
- how long it has been happening
- what time of day feels worst
- what sleep has been like recently

### 2. Set or update profile
Use `scripts/profile_manager.py` to store work style, sleep window, and energy goals.

### 3. Log energy entries
Use `scripts/energy_logger.py` to record entries with:
- date
- start/end time
- activity title and type
- energy change
- energy score
- short notes or tags

### 4. Generate summaries
Use:
- `scripts/daily_summary.py` for day-level patterns
- `scripts/weekly_summary.py` for recurring weekly insights

### 5. Respond conservatively
Use `references/output-template.md` and `references/intents-and-prompts.md`.
When confidence is low:
- state that this is a conservative first-pass view
- suggest low-cost adjustments first
- avoid medical or diagnostic language

## Output Rules

- Start with a short state judgment.
- Identify high-cost and high-recovery patterns.
- Give no more than 3 actions.
- Prefer reducing unnecessary drain over adding heavy optimization routines.
- Use clear stop signals when the user may need professional care.

## Resources

### scripts/
- `profile_manager.py`: manage user baseline information
- `energy_logger.py`: append energy entries
- `daily_summary.py`: summarize a day’s peaks, lows, drainers, and rechargers
- `weekly_summary.py`: summarize a week’s recurring patterns
- `common.py`: shared local storage helpers

### references/
- `data-schema.md`: local JSON schema
- `output-template.md`: response structure
- `intents-and-prompts.md`: intent and follow-up rules

## Storage Rules

Default storage root: `~/.energy-ledger/`

Files:
- `profile.json`
- `energy_entries.json`
- `daily_summaries.json`
- `weekly_summaries.json`
- `recommendations.json`

## Safety Boundary

This skill helps with self-observation and rhythm adjustment. It does not diagnose depression, anxiety, ADHD, sleep disorders, or medical fatigue causes. If the user describes persistent severe fatigue, emotional crisis, self-harm risk, or physical symptoms, recommend professional support.
