import re
from datetime import date

from pypdf import PdfReader


DATE_PATTERN = re.compile(
    r"(?<![\d/-])(?:"
    r"(?P<iso>\d{4}-\d{2}-\d{2})"
    r"|(?P<slash_month>\d{1,2})/(?P<slash_day>\d{1,2})"
    r"|(?P<korean_month>\d{1,2})\s*월\s*(?P<korean_day>\d{1,2})\s*일"
    r")(?![\d/-])"
)
EXAM_WORDS = ("시험", "중간고사", "기말고사")
ASSIGNMENT_WORDS = ("과제", "제출", "보고서")


def extract_events(pdf_file, course, default_year):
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
                if match.group("iso"):
                    due = date.fromisoformat(match.group("iso")).isoformat()
                else:
                    month = match.group("slash_month") or match.group("korean_month")
                    day = match.group("slash_day") or match.group("korean_day")
                    due = date(default_year, int(month), int(day)).isoformat()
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