# 📅 Smart Study Planner

> 강의계획서만 올리면 과제·시험 일정을 뽑아내고, 공강 시간에 공부 계획까지 자동으로 짜주는 대학생 학업 플래너

## 1. 프로젝트 개요

### 배경
대학생은 학기 초마다 과목별 강의계획서를 하나하나 읽으며 과제·시험 날짜를 정리하고, 수업 사이 공강 시간에 언제 무엇을 할지 직접 계획해야 합니다. 팀 프로젝트가 생기면 팀원들의 시간표를 맞춰 회의 시간을 잡는 것도 번거롭습니다.

기존 시간표 앱(에브리타임 등)은 **시간표를 보여주는 데** 집중하지만, 이 프로젝트는 **일정을 대신 짜주는 것**에 집중합니다.

### 주요 기능
| 기능 | 설명 | 담당 |
|---|---|---|
| 🗓 시간표 입력 | 이름별로 수업을 입력하면 팀원별 시간표 JSON으로 저장 (시간 겹침 경고) | D |
| 🤖 자동 스케줄러 | 마감일 순으로 과제를 정렬하고, 수업을 뺀 빈 시간에 공부 시간을 자동 배치 | B |
| 👥 팀 공통 빈 시간 | 팀원 시간표를 합쳐 모두 비어 있는 시간을 찾아 회의 시간 추천 | C |
| 📄 강의계획서 PDF 분석 | 강의계획서 PDF에서 과제·시험 일정을 자동 추출 | A |
| 🔥 주간 부하 히트맵 | 과제·시험이 몰리는 주를 색으로 미리 경고 | D |

### 동작 흐름
```
시간표 입력(D) ──┬──▶ 자동 스케줄러(B) ──▶ 내 공부 계획
                 └──▶ 팀 공통 빈 시간(C) ──▶ 팀 회의 시간
강의계획서 PDF(A) ──▶ 과제·시험 일정 ──▶ 자동 스케줄러(B)
```

### 팀원 및 역할
| 이름 | 파트 | GitHub |
|---|---|---|
| 예실 (팀장) | A. 강의계획서 PDF 분석 | [@Yesil-Jung](https://github.com/Yesil-Jung) |
| 수안 | B. 자동 스케줄러 | [@chsuan0615](https://github.com/chsuan0615) |
| 윤지 | C. 팀 공통 빈 시간 | [@sallyj05](https://github.com/sallyj05) |
| 서연 | D. 시간표 입력 + 주간 부하 히트맵 | [@lillian1203](https://github.com/lillian1203) |

## 2. 데모

<!-- TODO: 각 파트 화면 캡처나 GIF를 images/ 폴더에 넣고 경로 수정 -->
| 시간표 입력 | 자동 스케줄러 |
|---|---|
| ![](images/timetable.png) | ![](images/scheduler.png) |

| 팀 공통 빈 시간 | 강의계획서 분석 |
|---|---|
| ![](images/team_time_1.png) | ![](images/syllabus.png) |

| 주간 부하 히트맵 |
|---|
| ![](images/heatmap.png) |

### 👥 팀 공통 빈 시간 상세
| 1. 팀원 선택 & 공통 빈 시간 | 2. 시간표 한눈에 보기 |
|---|---|
| ![](images/team_time_1.png) | ![](images/team_time_2.png) |

## 3. 사용 패키지

| 패키지 | 버전 | 용도 |
|---|---|---|
| Python | 3.13.14 / 3.14.9 | 프로그램 실행 및 로직 구현 |
| streamlit | 1.67.0 | 웹 화면 |
| pandas | 3.1.2 | 시간표 및 일정 표 출력 |
| plotly | 7.2.0 | 주간 부하 히트맵 |
| pypdf | 7.2.0 | PDF 텍스트 추출 |

```bash
pip install -r requirements.txt
```
## 4. 실행 방법

```bash
git clone https://github.com/Yesil-Jung/smart-study-planner.git
cd smart-study-planner
pip install -r requirements.txt
streamlit run app.py
```
브라우저가 열리면 왼쪽 사이드바에서 기능을 선택합니다.

## 5. 폴더 구조

```
smart-study-planner/
├── app.py                     # 메인 화면
├── pages/                     # 사이드바 탭 (파트별 화면)
│   ├── 1_timetable_input.py   # D
│   ├── 2_scheduler.py         # B
│   ├── 3_team_time.py         # C
│   ├── 4_syllabus_upload.py   # A
│   └── 5_workload_heatmap.py  # D
├── modules/                   # 기능 로직
├── data/                      # 시간표 JSON, 샘플 데이터, 데이터 형식 문서
├── requirements.txt
└── README.md
```

데이터 형식은 [`data/README_format.md`](data/README_format.md)를 참고하세요.

## 6. 참고 자료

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
<!-- TODO: 각자 참고한 블로그·영상·코드 링크 추가 -->
