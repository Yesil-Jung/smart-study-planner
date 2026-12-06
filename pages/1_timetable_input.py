import datetime
import json
import re
from pathlib import Path

import pandas as pd
import streamlit as st

DATA_DIR = Path("data")
DAYS = ["월", "화", "수", "목", "금", "토", "일"]


def clean_name(name):
    """파일 이름에 쓸 수 없는 문자 제거"""
    return re.sub(r'[\\/:*?"<>|\s]', "", name.strip())


def get_path(owner):
    return DATA_DIR / f"timetable_{owner}.json"


def load_classes(owner):
    path = get_path(owner)
    if path.exists():
        with open(path, encoding="utf-8") as f:
            return json.load(f)["classes"]
    return []


def save_classes(owner, classes):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(get_path(owner), "w", encoding="utf-8") as f:
        json.dump({"owner": owner, "classes": classes}, f,
                  ensure_ascii=False, indent=2)


def is_overlap(new, classes):
    """같은 요일에 시간이 겹치는 수업이 있는지 검사"""
    for c in classes:
        if c["day"] == new["day"] and new["start"] < c["end"] and c["start"] < new["end"]:
            return c
    return None


st.title("내 시간표 입력")

# ---- 이름 입력 ----
name_input = st.text_input("이름", placeholder="예: 서연")
owner = clean_name(name_input)
if not owner:
    st.info("이름을 입력하면 시간표를 불러오거나 새로 만들 수 있어요.")
    st.stop()

# 이름이 바뀌면 그 사람의 시간표를 다시 불러오기
if st.session_state.get("owner") != owner:
    st.session_state.owner = owner
    st.session_state.classes = load_classes(owner)

classes = st.session_state.classes
st.caption(f"저장 파일: {get_path(owner)}")

# ---- 입력 폼 ----
with st.form("add_class", clear_on_submit=True):
    course = st.text_input("과목명")
    day = st.selectbox("요일", DAYS)
    col1, col2 = st.columns(2)
    start = col1.time_input("시작", value=datetime.time(9, 0), step=1800)
    end = col2.time_input("종료", value=datetime.time(10, 30), step=1800)
    submitted = st.form_submit_button("추가")

if submitted:
    new = {
        "course": course.strip(),
        "day": day,
        "start": start.strftime("%H:%M"),
        "end": end.strftime("%H:%M"),
    }
    if not new["course"]:
        st.error("과목명을 입력해주세요.")
    elif new["start"] >= new["end"]:
        st.error("종료 시간은 시작 시간보다 늦어야 해요.")
    elif (dup := is_overlap(new, classes)):
        st.error(f"'{dup['course']}' 수업과 시간이 겹쳐요.")
    else:
        classes.append(new)
        save_classes(owner, classes)
        st.success(f"{new['course']} 추가 완료")

# ---- 현재 시간표 ----
st.subheader(f"{owner}님의 시간표")
if classes:
    df = pd.DataFrame(classes)
    df["요일순"] = df["day"].map(DAYS.index)
    df = df.sort_values(["요일순", "start"]).drop(columns="요일순")
    st.dataframe(df, width="stretch", hide_index=True)

    labels = [f"{c['day']} {c['start']}~{c['end']} {c['course']}" for c in classes]
    target = st.selectbox("삭제할 수업", labels)
    if st.button("삭제"):
        classes.pop(labels.index(target))
        save_classes(owner, classes)
        st.rerun()
else:
    st.info("아직 등록된 수업이 없어요.")