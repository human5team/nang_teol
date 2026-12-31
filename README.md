# 냉털셰프 AI

냉장고 재료로 요리를 추천하는 한국어 웹앱입니다. 현재는 네 탭 이동과 Flask 연결 확인만 동작합니다. Gemini 호출, 사진 분석, 프로필 저장은 아직 구현하지 않았습니다.

## 로컬 실행

Node.js 22.12 이상과 Python 3.12 기준입니다. 프로젝트 루트에서 두 터미널을 사용합니다.

### Flask · PowerShell

```powershell
python -m venv backend/.venv
backend/.venv/Scripts/python.exe -m pip install -r backend/requirements.txt
backend/.venv/Scripts/python.exe -m flask --app backend.app run --port 5000
```

macOS와 Linux에서는 가상환경 실행 경로를 `backend/.venv/bin/python`으로 바꿉니다.

### React · Vite

```sh
cd frontend
npm ci
npm run dev
```

http://localhost:5173 에서 화면을 확인합니다. Vite는 /api 요청을 127.0.0.1:5000으로 전달합니다. 초기 실행에는 API 키가 필요 없습니다.

## 검증

```powershell
backend/.venv/Scripts/python.exe -m unittest discover -s backend
npm --prefix frontend run build
```

- GET /api/health → 200
- POST /api/chef/chat 및 POST /api/scan → 구현 전에는 501

## 설계 문서

- [제품·기술 명세서 v1.3](docs/냉털셰프%20AI%20제품·기술%20명세서%20v1.3.md)
- [MVP 목표 API 계약](docs/FridgeChef-v1.3.openapi.json)
