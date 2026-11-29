import re
from datetime import date

from pypdf import PdfReader


DATE_PATTERN = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
EXAM_WORDS = ("시험", "중간고사", "기말고사")
ASSIGNMENT_WORDS = ("과제", "제출", "보고서")


def extract_events(pdf_file, course):
    reader = PdfReader(pdf_file)
    events = []
    has_text = False

    for page in reader.pages:
        text = page.extract_text() or ""
        has_text = has_text or bool(text.strip())

        for line in text.splitlines():
            match = DATE_PATTERN.search(line)
            if match is None:
                continue

            if any(word in line for word in EXAM_WORDS):
                event_type = "시험"
            elif any(word in line for word in ASSIGNMENT_WORDS):
                event_type = "과제"
            else:
                continue

            try:
                due = date.fromisoformat(match.group()).isoformat()
            except ValueError:
                continue

            title = DATE_PATTERN.sub("", line, count=1).strip(" :|-–—")
            events.append({
                "course": course,
                "title": title,
                "type": event_type,
                "due": due,
            })

    if not has_text:
        raise ValueError("글자를 선택할 수 있는 PDF를 올려주세요.")

    return events