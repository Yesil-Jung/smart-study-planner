import json
import streamlit as st

from pathlib import Path
from datetime import date, timedelta
from scheduler import create_schedule
from free_time import find_free_slots

st.title("📚 스마트 학업 플래너")
st.subheader("자동 스케줄러")

# 여러 과제를 저장할 목록
if "tasks" not in st.session_state:
    st.session_state.tasks = []


# 중복 일정 검사 함수
def is_duplicate(task):
    return any(
        t["course"].strip() == task["course"].strip()
        and t["title"].strip() == task["title"].strip()
        and t["due"] == task["due"]
        and t["type"] == task["type"]
        for t in st.session_state.tasks
    )


# A 파트 일정 데이터 불러오기
st.subheader("강의계획서에서 추출된 일정")

events = st.session_state.get("syllabus_events", [])

if events:
    st.dataframe(events, hide_index=True)

    for i, event in enumerate(events):
        st.write(
            f"{event['course']} - {event['title']} "
            f"({event['type']}, {event['due']})"
        )

        event_hours = st.number_input(
            "예상 소요 시간 (시간)",
            min_value=1,
            max_value=24,
            value=3,
            key=f"event_hours_{i}"
        )

        if st.button("일정 추가", key=f"add_event_{i}"):
            task = {
                "course": event["course"],
                "title": event["title"],
                "type": event["type"],
                "due": event["due"],
                "hours": event_hours
            }

            if is_duplicate(task):
                st.warning("이미 등록된 일정입니다.")
            else:
                st.session_state.tasks.append(task)
                st.success("일정이 추가되었습니다!")

else:
    st.info("강의계획서에서 추출된 일정이 없습니다.")

st.divider()

# 직접 과제 입력
st.subheader("과제 직접 등록")

course = st.text_input("과목명", "자료구조")
task_name = st.text_input("과제 이름", "과제2")

due_date = st.date_input(
    "과제 마감일",
    value=date.today() + timedelta(days=7)
)

hours = st.number_input(
    "예상 소요 시간 (시간)",
    min_value=1,
    max_value=24,
    value=3
)

# 과제 추가 및 중복 검사
if st.button("과제 추가"):
    task = {
        "course": course.strip(),
        "title": task_name.strip(),
        "type": "과제",
        "due": due_date.isoformat(),
        "hours": hours
    }

    if is_duplicate(task):
        st.warning("이미 등록된 과제입니다.")
    else:
        st.session_state.tasks.append(task)
        st.success("과제가 추가되었습니다!")

# 등록된 과제 확인
if st.session_state.tasks:
    st.subheader("등록된 과제 및 시험")
    st.dataframe(st.session_state.tasks, hide_index=True)

    if st.button("과제 전체 삭제"):
        st.session_state.tasks = []
        st.rerun()

# D 파트 시간표 데이터 불러오기
data_path = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "timetable_seoyeon.json"
)

if "classes" in st.session_state:
    classes = st.session_state.classes

elif data_path.exists():
    with open(data_path, encoding="utf-8") as f:
        classes = json.load(f)["classes"]

else:
    st.warning("시간표 데이터가 없습니다.")
    st.stop()

st.subheader("연동된 수업 시간표")

if classes:
    st.dataframe(classes, hide_index=True)
else:
    st.info("등록된 수업이 없습니다.")

# 앞으로 7일 동안 빈 시간 계산
weekdays = ["월", "화", "수", "목", "금", "토", "일"]
tomorrow = date.today() + timedelta(days=1)

free_slots = []

for i in range(7):
    target = tomorrow + timedelta(days=i)
    day = weekdays[target.weekday()]

    slots = find_free_slots(
        classes,
        target.isoformat(),
        day
    )

    free_slots.extend(slots)

# 여러 과제 자동 배치
if st.button("공부 계획 생성"):
    if not st.session_state.tasks:
        st.warning("먼저 과제를 추가해 주세요.")

    else:
        today = date.today().isoformat()

        # 마감일이 지난 과제 분리
        expired_tasks = [
            task for task in st.session_state.tasks
            if task["due"] < today
        ]

        valid_tasks = [
            task for task in st.session_state.tasks
            if task["due"] >= today
        ]

        # 마감일이 지난 과제 안내
        if expired_tasks:
            st.warning(
                "마감일이 지난 일정은 공부 계획에서 제외됩니다."
            )

            for task in expired_tasks:
                st.write(
                    f"- {task['course']} / {task['title']} "
                    f"(마감일: {task['due']})"
                )

        # 기존 배치 정책상 오늘 마감인 일정도 배치 불가
        today_tasks = [
            task for task in valid_tasks
            if task["due"] == today
        ]

        if today_tasks:
            st.warning(
                "오늘 마감인 일정은 내일부터 생성되는 "
                "공부 계획에 배치할 수 없습니다."
            )

        if valid_tasks:
            schedule = create_schedule(
                valid_tasks,
                free_slots
            )

            if schedule:
                st.success("공부 계획이 생성되었습니다!")
                st.dataframe(schedule, hide_index=True)

            else:
                st.warning(
                    "마감일 전 배치 가능한 시간이 없습니다."
                )

        else:
            st.info("공부 계획에 배치할 유효한 일정이 없습니다.")