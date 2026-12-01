import streamlit as st
from pypdf.errors import PdfReadError

from syllabus_parser import extract_events


st.title("강의계획서 PDF 업로드")

with st.form("syllabus_upload"):
    course = st.text_input("과목명", placeholder="예: AI 프로그래밍")
    uploaded_pdf = st.file_uploader("강의계획서", type=["pdf"])
    submitted = st.form_submit_button("일정 추출")

if submitted:
    if not course.strip() or uploaded_pdf is None:
        st.warning("과목명을 입력하고 PDF 파일을 올려주세요.")
    else:
        try:
            events = extract_events(uploaded_pdf, course.strip())
        except (PdfReadError, ValueError) as error:
            st.error(f"PDF를 처리할 수 없어요. {error}")
        else:
            st.session_state["syllabus_events"] = events
            if events:
                st.success(f"일정 {len(events)}건을 찾았어요.")
                st.dataframe(events, hide_index=True)
            else:
                st.info("일정을 찾지 못했어요. 일정 이름과 YYYY-MM-DD 날짜가 같은 줄에 있는지 확인해주세요.")