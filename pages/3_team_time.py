"""팀 공통 빈 시간 화면 (C 담당)"""

import os
import sys
import json

import pandas as pd
import streamlit as st

# modules 폴더를 불러올 수 있게 프로젝트 최상위 폴더를 경로에 추가
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(ROOT)

from modules.team_time import (
    DAYS, DAY_START, DAY_END, SLOT,
    to_minutes, to_hhmm, get_busy_slots, find_common_free,
)

st.title("👥 팀 공통 빈 시간 찾기")
st.caption("팀원 시간표를 합쳐서 모두 비어 있는 시간을 찾아줘요.")

# 1. 시간표 불러오기
#    - data/timetable_*.json : D 화면(내 시간표 입력)에서 저장한 팀원별 시간표
#    - 파일 업로드 : 아직 저장 안 된 팀원 시간표 추가
#    - 둘 다 없으면 샘플 데이터 사용
DATA_DIR = os.path.join(ROOT, "data")


def load_saved_timetables():
    tables = []
    for name in sorted(os.listdir(DATA_DIR)):
        if name.startswith("timetable_") and name.endswith(".json"):
            with open(os.path.join(DATA_DIR, name), encoding="utf-8") as f:
                tables.append(json.load(f))
    return tables


timetables = load_saved_timetables()

uploaded = st.file_uploader("팀원 시간표 JSON 추가 (여러 개 가능)", type="json",
                            accept_multiple_files=True)
for file in uploaded or []:
    data = json.load(file)
    # 한 명짜리(dict)와 여러 명짜리(list) 둘 다 받기
    timetables.extend(data if isinstance(data, list) else [data])

# 같은 이름이 여러 번 있으면 마지막(업로드한) 시간표 하나만 사용
timetables = list({t["owner"]: t for t in timetables}.values())

if not timetables:
    st.info("저장된 시간표가 없어서 샘플 데이터를 보여드려요.")
    with open(os.path.join(DATA_DIR, "sample_timetables.json"), encoding="utf-8") as f:
        timetables = json.load(f)

# 2. 팀원 선택
names = [t["owner"] for t in timetables]
selected = st.multiselect("팀원 선택", names, default=names)
min_hours = st.slider("최소 빈 시간 (시간)", 0.5, 3.0, 1.0, step=0.5)

if st.button("빈 시간 찾기", type="primary"):
    chosen = [t for t in timetables if t["owner"] in selected]
    if len(chosen) < 2:
        st.warning("팀원을 2명 이상 선택해주세요.")
        st.stop()

    free = find_common_free(chosen, min_minutes=int(min_hours * 60))

    # 3. 결과 텍스트
    st.subheader("✅ 모두 가능한 시간")
    for day in DAYS:
        # "~"는 취소선으로 해석되므로 앞에 역슬래시를 붙여 글자 그대로 표시
        text = ", ".join(f"{s}\\~{e}" for s, e in free[day]) or "없음"
        st.write(f"**{day}**: {text}")

    # 4. 색칠된 시간표 (초록 = 모두 빔)
    st.subheader("🗓 한눈에 보기")
    busy = get_busy_slots(chosen)
    times = list(range(to_minutes(DAY_START), to_minutes(DAY_END), SLOT))
    table = pd.DataFrame(
        {day: ["" if t not in busy[day] else "수업" for t in times] for day in DAYS},
        index=[to_hhmm(t) for t in times],
    )

    def color(cell):
        return "background-color: #ffcdd2" if cell else "background-color: #c8e6c9"

    st.dataframe(table.style.map(color), height=600, width="stretch")
