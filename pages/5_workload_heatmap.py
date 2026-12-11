import sys
from pathlib import Path

# modules 폴더를 불러올 수 있도록 프로젝트 루트를 경로에 추가
ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))

import plotly.express as px
import streamlit as st

from modules.workload import build_workload, heavy_weeks, load_events, weekly_totals

EVENTS_PATH = ROOT / "data" / "sample_events.json"

st.title("주간 과제 부하 히트맵")
st.caption("마감일 기준으로 그 주에 몰린 예상 소요 시간을 보여줘요.")

threshold = st.slider("경고 기준 (주당 시간)", 5, 30, 10)

# 우선순위: 방금 업로드한 일정(session_state) → 없으면 샘플 데이터
uploaded = st.session_state.get("syllabus_events")
if uploaded:
    events = uploaded
    st.caption("📄 업로드한 강의계획서 일정을 사용 중이에요.")
else:
    events = load_events(EVENTS_PATH)
    st.caption("ℹ️ 업로드한 일정이 없어서 샘플 데이터를 보여줘요. 강의계획서를 먼저 업로드해보세요.")

pivot = build_workload(events)

if pivot.empty:
    st.warning("표시할 일정 데이터가 없습니다. 강의계획서를 먼저 업로드해 주세요.")
    st.stop()

week_labels = [f"{w.strftime('%m/%d')} 주" for w in pivot.index]

# ---- 경고 ----
for week, total in heavy_weeks(pivot, threshold):
    st.warning(f"⚠️ {week.strftime('%m/%d')} 주는 예상 {total:g}시간으로 과제가 몰려 있어요.")

# ---- 히트맵 ----
fig = px.imshow(
    pivot.values,
    x=list(pivot.columns),
    y=week_labels,
    text_auto=True,
    color_continuous_scale="YlOrRd",
    aspect="auto",
    labels={"x": "요일", "y": "주", "color": "시간"},
)
st.plotly_chart(fig, width="stretch")

# ---- 주별 합계 ----
st.subheader("주별 합계")
totals = weekly_totals(pivot)
totals.index = week_labels
st.bar_chart(totals)

# ---- 일정 목록 ----
with st.expander("일정 목록 보기"):
    st.dataframe(events, width="stretch")