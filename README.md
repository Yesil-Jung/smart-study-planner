
# 📅 Smart Study Planner

> 강의계획서만 올리면 과제·시험 일정을 뽑아내고, 공강 시간에 공부 계획까지 자동으로 짜주는 대학생 학업 플래너

## 1. 프로젝트 개요

### 배경

대학생은 학기 초마다 과목별 강의계획서를 하나하나 읽으며 과제·시험 날짜를 정리하고, 수업 사이 공강 시간에 언제 무엇을 할지 직접 계획해야 합니다. 팀 프로젝트가 생기면 팀원들의 시간표를 맞춰 회의 시간을 잡는 것도 번거롭습니다.

기존 시간표 앱(에브리타임 등)은 **시간표를 보여주는 데** 집중하지만, 이 프로젝트는 **일정을 대신 짜주는 것**에 집중합니다.

### 주요 기능

| 기능 | 설명 | 담당 |
|---|---|---|
| 🗓 시간표 입력 | 이름별로 수업을 입력하면 팀원별 시간표 JSON으로 저장하며, 수업 시간이 겹칠 경우 경고 | D |
| 🤖 자동 스케줄러 | 마감일 순으로 과제를 정렬하고, 수업을 제외한 빈 시간에 공부 시간을 자동 배치 | B |
| 👥 팀 공통 빈 시간 | 팀원 시간표를 합쳐 모두 비어 있는 시간을 찾아 회의 시간 추천 | C |
| 📄 강의계획서 PDF 분석 | 강의계획서 PDF에서 과제·시험 일정을 자동 추출 | A |
| 🔥 주간 부하 히트맵 | 과제·시험이 몰리는 주를 색으로 시각화하고 과부하 경고 제공 | D |

### 세부 기능

- 강의계획서 PDF 업로드 및 적용 연도 설정
- 추출된 과제·시험 일정의 자동 스케줄러 및 히트맵 연동
- 직접 등록 및 PDF 추출 일정의 중복 등록 방지
- 마감일이 지난 일정에 대한 안내 및 공부 계획 배치 제외
- 수업 시간과 겹치지 않는 공부 계획 자동 생성
- 팀원별 시간표를 활용한 공통 빈 시간 탐색
- 주간 예상 학업 시간 시각화 및 경고 기준 설정
- 히트맵에 표시할 일정이 없는 경우 안내 메시지 출력

### 동작 흐름

```
시간표 입력(D)
    ├──▶ 자동 스케줄러(B) ──▶ 내 공부 계획
    └──▶ 팀 공통 빈 시간(C) ──▶ 팀 회의 시간

강의계획서 PDF(A)
    └──▶ 과제·시험 일정 추출
             ├──▶ 자동 스케줄러(B) ──▶ 내 공부 계획
             └──▶ 주간 부하 히트맵(D) ──▶ 과부하 경고
```

### 팀원 및 역할

| 이름 | 파트 | GitHub |
|---|---|---|
| 예실 (팀장) | A. 강의계획서 PDF 분석 | [@Yesil-Jung](https://github.com/Yesil-Jung) |
| 수안 | B. 자동 스케줄러 | [@chsuan0615](https://github.com/chsuan0615) |
| 윤지 | C. 팀 공통 빈 시간 | [@sallyj05](https://github.com/sallyj05) |
| 서연 | D. 시간표 입력 + 주간 부하 히트맵 | [@lillian1203](https://github.com/lillian1203) |

## 2. 데모

| 시간표 입력 | 자동 스케줄러 |
|---|---|
| ![시간표 입력](images/timetable.png) | ![자동 스케줄러](images/scheduler.png) |

| 팀 공통 빈 시간 | 강의계획서 분석 |
|---|---|
| ![팀 공통 빈 시간](images/team_time_1.png) | ![강의계획서 분석](images/syllabus.png) |

| 주간 부하 히트맵 |
|---|
| ![주간 부하 히트맵](images/heatmap.png) |

### 👥 팀 공통 빈 시간 상세

| 1. 팀원 선택 & 공통 빈 시간 | 2. 시간표 한눈에 보기 |
|---|---|
| ![공통 빈 시간 탐색](images/team_time_1.png) | ![팀원 시간표 시각화](images/team_time_2.png) |

## 3. 사용 패키지 및 실행 환경

다음 버전은 최종 기능 테스트에 사용한 실행 환경입니다.

| 패키지 | 버전 | 용도 |
|---|---|---|
| Python | 3.13.17 | 프로그램 실행 및 로직 구현 |
| streamlit | 1.68.0 | 웹 화면 구현 |
| pandas | 3.1.2 | 시간표 및 일정 데이터 처리와 표 출력 |
| plotly | 7.2.0 | 주간 부하 히트맵 시각화 |
| pypdf | 7.3.1 | PDF 텍스트 추출 |

필요한 라이브러리는 `requirements.txt`에 명시되어 있습니다.

## 4. 설치 및 실행 방법

### 4-1. 프로젝트 다운로드

```bash
git clone https://github.com/Yesil-Jung/smart-study-planner.git
cd smart-study-planner
```

### 4-2. Python 가상환경 생성 및 활성화

Python 3.13 환경 사용을 권장합니다.

**Windows (PowerShell)**

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3.13 -m venv .venv
source .venv/bin/activate
```

### 4-3. 라이브러리 설치

```bash
python -m pip install -r requirements.txt
```

### 4-4. 프로그램 실행

```bash
python -m streamlit run app.py
```

브라우저가 자동으로 열리면 왼쪽 사이드바에서 원하는 기능을 선택합니다.

자동으로 열리지 않는 경우 다음 주소로 접속합니다.

http://localhost:8501

프로그램을 종료하려면 터미널에서 `Ctrl + C`를 누릅니다.

### 4-5. 주요 기능 사용 방법

1. **시간표 입력:** 이름과 수업 정보를 입력하고 시간표를 저장합니다.
2. **강의계획서 PDF 분석:** 과목명과 적용 연도를 설정하고 PDF를 업로드하여 과제·시험 일정을 추출합니다.
3. **자동 스케줄러:** 추출된 일정을 등록하거나 과제를 직접 추가하고, 저장된 시간표를 활용하여 공부 계획을 생성합니다.
4. **팀 공통 빈 시간:** 팀원들의 시간표를 선택하여 공통으로 비어 있는 시간을 확인합니다.
5. **주간 부하 히트맵:** 주간 예상 학업 시간과 과부하 경고를 확인합니다.

강의계획서 분석은 `data/sample_syllabus.pdf` 파일을 이용하여 테스트할 수 있습니다.

PDF의 형식이나 날짜 표기 방식에 따라 일정 추출 결과가 달라질 수 있습니다.

## 5. 폴더 구조

```
smart-study-planner/
├── app.py                     # 메인 화면
├── pages/                     # 파트별 Streamlit 화면
│   ├── 1_timetable_input.py   # D. 시간표 입력
│   ├── 2_scheduler.py         # B. 자동 스케줄러
│   ├── 3_team_time.py          # C. 팀 공통 빈 시간
│   ├── 4_syllabus_upload.py   # A. 강의계획서 PDF 분석
│   └── 5_workload_heatmap.py   # D. 주간 부하 히트맵
├── modules/                   # 기능별 핵심 로직
│   ├── syllabus_parser.py     # PDF 일정 추출
│   ├── team_time.py           # 팀 공통 빈 시간 계산
│   └── workload.py            # 주간 학업 부하 계산
├── data/                      # 데이터 및 테스트 자료
│   ├── README_format.md       # 공통 데이터 형식 설명
│   ├── sample_events.json     # 샘플 일정
│   ├── sample_syllabus.pdf    # 샘플 강의계획서
│   ├── sample_timetables.json # 샘플 시간표
│   └── timetable_*.json       # 이름별 저장 시간표
├── images/                    # 기능별 실행 결과 이미지
│   ├── timetable.png
│   ├── scheduler.png
│   ├── team_time_1.png
│   ├── team_time_2.png
│   ├── syllabus.png
│   └── heatmap.png
├── free_time.py               # 공부 가능 시간 계산
├── scheduler.py               # 자동 일정 배치 로직
├── .gitignore                 # Git 추적 제외 설정
├── requirements.txt           # 필수 라이브러리 및 버전
└── README.md                  # 프로젝트 설명 문서
```

데이터 형식은 [`data/README_format.md`](data/README_format.md)를 참고하세요.

## 6. Git 및 협업 방식

본 프로젝트는 Git과 GitHub를 활용하여 팀원 간 협업 및 소스코드 버전 관리를 진행했습니다.

- 기능별 독립 브랜치 생성
- 담당 기능 개발 및 Commit
- Pull Request를 통한 코드 검토
- 수정 요청 및 피드백 반영
- 개별 기능 테스트와 파트 간 연동 테스트
- 검토 완료 후 main 브랜치 병합
- README 및 라이브러리 버전 통합 관리

팀원 간 데이터 형식을 공유하여 각 기능이 서로 연동될 수 있도록 구현했습니다.

## 7. 참고 자료

- [Streamlit 공식 문서](https://docs.streamlit.io)
- [Streamlit Multipage apps](https://docs.streamlit.io/develop/concepts/multipage-apps)
- [pypdf 공식 문서](https://pypdf.readthedocs.io)
- [When2meet](https://www.when2meet.com) — 팀 공통 빈 시간 아이디어 참고
- [Reclaim.ai](https://reclaim.ai) — 자동 일정 배치 아이디어 참고
- [Deadliner (GitHub)](https://github.com/ramneek1-exe/deadliner) — 강의계획서 일정 추출 아이디어 참고
- [Plotly imshow (히트맵)](https://plotly.com/python/imshow/)
- [pandas pivot_table](https://pandas.pydata.org/docs/reference/api/pandas.pivot_table.html)
- [Streamlit st.plotly_chart](https://docs.streamlit.io/develop/api-reference/charts/st.plotly_chart)
- [Python datetime 공식 문서](https://docs.python.org/3/library/datetime.html) — 날짜 및 시간 계산
- [Python json 공식 문서](https://docs.python.org/3/library/json.html) — 시간표 데이터 연동
