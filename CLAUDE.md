# CLAUDE.md

이 파일은 이 저장소에서 작업하는 Claude Code(claude.ai/code)를 위한 안내서입니다.

## 작업 규칙

- 사용자는 코딩 초보자입니다. 설명은 쉬운 한국어로 합니다.
- 코드에는 한국어 주석을 답니다.
- 새 패키지를 설치하기 전에 왜 필요한지 먼저 설명합니다.
- 파이썬 실행은 `uv run`, 패키지 설치는 `uv add`를 사용합니다.
- 사용자 입력(`input()` 등)을 받는 프로그램은 직접 실행하지 않고, 사용자가 실행할 명령만 알려 줍니다.
- 커밋 메시지는 한국어로, 무엇을 했는지 한 줄로 씁니다.
- 기능이 완성되고 동작을 확인하면, 커밋하기 전에 사용자에게 커밋할지 물어봅니다.

## 프로그램 개요

터미널에서 쓰는 할 일 관리 프로그램입니다. `uv init --no-package`로 만든 애플리케이션(application)이라 `src/` 구조나 빌드 백엔드(build backend) 설정이 없습니다.

- **기능:** 메뉴(1. 목록 보기, 2. 추가, 3. 완료, 4. 삭제, 5. 종료, 6. 검색)를 5번을 고를 때까지 반복해서 보여 줍니다. 목록은 rich의 `Table`로 번호·상태·할 일 표를 그립니다. 검색은 제목에 검색어가 들어간 할 일만 보여 주며(영어 대소문자 무시), 번호는 원래 목록의 번호를 그대로 씁니다. 상태는 완료가 초록색, 미완료가 노란색입니다.
- **파일 구조:** 코드는 모두 `main.py` 한 파일에 있습니다. 메뉴마다 함수가 하나씩 있고(`show_todos`, `add_todo`, `complete_todo`, `delete_todo`, `search_todos`), 표 그리기는 `print_table`이 (번호, 할 일) 묶음을 받아 함께 처리합니다. 완료와 삭제는 번호 고르기를 `ask_number`로 함께 씁니다. `main()`이 메뉴 반복을 담당합니다.
- **데이터 저장:** 할 일은 `{"title": str, "done": bool}` 딕셔너리(dictionary)의 리스트(list)입니다. `main.py`와 같은 폴더의 `todos.json`에 UTF-8로 저장합니다(`ensure_ascii=False`, `indent=2`). 시작할 때 `load_todos()`로 불러오고(파일이 없으면 빈 목록), 추가·완료·삭제 직후 매번 `save_todos()`로 전체를 다시 씁니다. `todos.json`의 형식이 깨졌을 때의 처리는 아직 없습니다.
- 할 일 제목은 rich `Text`로 감싸 출력합니다. 제목 안의 `[대괄호]`가 rich 마크업(markup)으로 해석되지 않게 하려는 것이니 유지하세요.

## 도구

- Python 3.15 (`.python-version`에 고정, `requires-python = ">=3.15"`).
- 외부 패키지: `rich`(표와 색상 출력).
- 의존성(dependency)은 uv로만 관리합니다. `pyproject.toml`을 직접 고치거나 pip을 쓰지 말고 `uv add <패키지>` / `uv add --dev <패키지>` / `uv remove <패키지>`를 사용해야 `uv.lock`과 어긋나지 않습니다.
- `uv run`으로 실행해야 프로젝트의 `.venv`(가상환경, virtual environment)를 사용합니다.

## 명령어

```sh
uv sync              # uv.lock 기준으로 .venv 생성/갱신
uv run main.py       # 앱 실행 (입력을 받으므로 사용자가 실행)
```

메뉴 없이 함수만 확인할 때는 `main`을 import해서 호출합니다. `if __name__ == "__main__"` 덕분에 import만으로는 메뉴가 뜨지 않습니다. 실제 `todos.json`을 건드리지 않도록 `main.TODO_FILE`을 임시 경로로 바꿔서 시험하세요.

```sh
uv run python -c "import main; main.show_todos([{'title': '예시', 'done': True}])"
```

테스트 프레임워크, 린터(linter), 포매터(formatter)는 아직 설정되지 않았습니다. 추가하면(예: `uv add --dev pytest ruff`) 테스트 하나만 실행하는 방법을 포함해 여기에 명령어를 기록하세요.
