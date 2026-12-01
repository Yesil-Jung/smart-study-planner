# smart-study-planner

## 강의계획서 PDF 업로드 실행 방법

프로젝트 폴더에서 아래 명령을 순서대로 실행합니다.

```powershell
python -m pip install streamlit pypdf
python -m streamlit run pages/4_syllabus_upload.py
```

과목명에 `AI 프로그래밍`을 입력하고 `data/sample_syllabus.pdf`를 올린 뒤
**일정 추출**을 누릅니다. 과제 1건과 시험 1건이 표에 표시됩니다.