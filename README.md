# vibe-todo

터미널에서 쓰는 간단한 할 일 관리 프로그램입니다. 할 일을 추가하고, 완료 표시하고, 지우고, 검색할 수 있습니다. 목록은 [rich](https://github.com/Textualize/rich)로 색이 들어간 표로 보여 줍니다.

## 기능

| 메뉴 | 하는 일 |
|---|---|
| 1. 목록 보기 | 모든 할 일을 번호·상태·할 일 표로 보여 줍니다. 완료는 초록색, 미완료는 노란색입니다. |
| 2. 추가 | 새 할 일을 입력해 목록에 넣습니다. |
| 3. 완료 | 번호를 골라 그 할 일을 완료로 표시합니다. |
| 4. 삭제 | 번호를 골라 그 할 일을 목록에서 지웁니다. |
| 5. 종료 | 프로그램을 끝냅니다. |
| 6. 검색 | 검색어가 제목에 들어간 할 일만 보여 줍니다. 영어 대소문자는 구분하지 않고, 번호는 전체 목록의 번호를 그대로 보여 줍니다. |

할 일은 프로그램 폴더의 `todos.json` 파일에 저장됩니다. 프로그램을 껐다 켜도 목록이 남아 있습니다.

## 준비물

- [uv](https://docs.astral.sh/uv/): 파이썬과 패키지를 관리하는 도구
- Python 3.15 이상: 없으면 uv가 알아서 내려받습니다.

uv가 없다면 아래 명령으로 설치합니다.

```sh
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## 설치

```sh
git clone https://github.com/WinDevYS/vibe-todo.git
cd vibe-todo
uv sync
```

`uv sync`는 프로젝트 폴더 안에 가상환경(`.venv`)을 만들고 필요한 패키지(rich)를 설치합니다.

## 실행

```sh
uv run main.py
```

메뉴가 나오면 번호를 입력해 사용합니다.

```
===== 할 일 관리 =====
1. 목록 보기  2. 추가  3. 완료  4. 삭제  5. 종료  6. 검색
메뉴를 선택하세요:
```
