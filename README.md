# 학교축제 방문자 사전 등록 앱

Streamlit과 GitHub, 일반 구글 시트(Google Apps Script 웹 앱)를 연동한 학교축제 방문자 사전 등록 웹앱입니다.

## 구성 요소
- `app.py`: 방문자 입력 폼, 등록완료 처리, 자동 QR 코드 생성 화면
- `requirements.txt`: Python 의존성 목록
- `apps_script.gs`: 구글 시트(`학교축제외부방문자.csv`)에 행을 추가하는 Apps Script 코드

## 설정 순서
1. 구글 드라이브에서 스프레드시트를 만들고 이름을 `학교축제외부방문자.csv`로 지정합니다.
2. 시트의 **확장 프로그램 > Apps Script**에 `apps_script.gs` 내용을 붙여넣고 **웹 앱**으로 배포합니다.
   - 실행 주체: `나`
   - 액세스 권한: `모든 사용자`
3. GitHub 저장소에 `app.py`, `requirements.txt`, `.gitignore`를 업로드합니다.
4. Streamlit Community Cloud에서 GitHub 저장소를 연결하고 **Secrets**에 아래 값을 추가합니다.
   ```toml
   APPS_SCRIPT_URL = "배포한_웹_앱_URL"
