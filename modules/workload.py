import json
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

DAYS = ["월", "화", "수", "목", "금", "토", "일"]
DEFAULT_HOURS = {"과제": 3, "시험": 5, "퀴즈": 1}


def load_events(path):
    """일정 JSON 파일 읽기 (없으면 빈 리스트)"""
    path = Path(path)
    if not path.exists():
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def fill_hours(events):
    """hours가 없는 일정은 type별 기본값으로 채우기"""
    filled = []
    for e in events:
        e = dict(e)
        if e.get("hours") is None:
            e["hours"] = DEFAULT_HOURS.get(e.get("type"), 2)
        filled.append(e)
    return filled


def week_start(d):
    """해당 날짜가 속한 주의 월요일"""
    return d - timedelta(days=d.weekday())


def build_workload(events):
    """행=주(월요일 날짜), 열=요일, 값=그날 마감 일정의 hours 합"""
    events = fill_hours(events)
    if not events:
        return pd.DataFrame()

    rows = []
    for e in events:
        d = date.fromisoformat(e["due"])
        rows.append({"week": week_start(d), "day": DAYS[d.weekday()], "hours": e["hours"]})

    pivot = pd.DataFrame(rows).pivot_table(
        index="week", columns="day", values="hours", aggfunc="sum", fill_value=0
    )
    pivot = pivot.reindex(columns=DAYS, fill_value=0).sort_index()

    # 일정이 없는 중간 주도 0으로 채워서 표시
    weeks, w = [], pivot.index.min()
    while w <= pivot.index.max():
        weeks.append(w)
        w += timedelta(days=7)
    return pivot.reindex(weeks, fill_value=0)


def weekly_totals(pivot):
    """주별 총 시간"""
    return pivot.sum(axis=1)


def heavy_weeks(pivot, threshold):
    """주간 합계가 기준 이상인 주 목록 [(월요일 날짜, 합계), ...]"""
    totals = weekly_totals(pivot)
    return [(w, t) for w, t in totals.items() if t >= threshold]