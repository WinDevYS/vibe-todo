# 할 일 관리 프로그램
# 할 일 목록은 todos.json 파일에 저장되어, 프로그램을 껐다 켜도 남아 있습니다.

# json: 파이썬 데이터를 JSON 형식의 글자로 바꾸거나 되돌리는 기본 모듈(module)
# Path: 파일 경로를 다루는 기본 도구
# rich: 터미널에 색깔과 표를 보기 좋게 출력해 주는 외부 패키지(uv add rich로 설치)
import json
from pathlib import Path

from rich.console import Console
from rich.table import Table
from rich.text import Text

# Console: rich로 화면에 출력할 때 쓰는 도구입니다.
console = Console()

# 저장 파일 위치: main.py와 같은 폴더의 todos.json
# (__file__은 지금 실행 중인 main.py의 경로입니다. 어느 폴더에서 실행해도 같은 파일을 씁니다.)
TODO_FILE = Path(__file__).parent / "todos.json"


def load_todos():
    """todos.json에서 할 일 목록을 불러옵니다. 파일이 없으면 빈 목록을 돌려줍니다."""
    if not TODO_FILE.exists():
        return []
    # encoding="utf-8"은 한글이 깨지지 않게 읽기 위한 설정입니다.
    text = TODO_FILE.read_text(encoding="utf-8")
    # json.loads: JSON 글자를 파이썬 리스트/딕셔너리로 바꿉니다.
    return json.loads(text)


def save_todos(todos):
    """할 일 목록을 todos.json에 저장합니다."""
    # json.dumps: 파이썬 리스트/딕셔너리를 JSON 글자로 바꿉니다.
    # ensure_ascii=False는 한글을 그대로 저장하고, indent=2는 보기 좋게 줄을 맞춥니다.
    text = json.dumps(todos, ensure_ascii=False, indent=2)
    TODO_FILE.write_text(text, encoding="utf-8")


def show_todos(todos):
    """할 일 목록을 번호, 상태, 할 일 세 칸짜리 표로 보여 줍니다."""
    if not todos:
        print("할 일이 없습니다.")
        return
    # enumerate(..., start=1)은 1부터 번호를 붙여 (번호, 할 일) 묶음을 만들어 줍니다.
    print_table(list(enumerate(todos, start=1)), "할 일 목록")


def print_table(rows, title):
    """(번호, 할 일) 묶음의 리스트를 받아 표로 그립니다.
    번호를 따로 받는 이유: 검색 결과에서도 원래 목록의 번호를 그대로 보여 주기 위해서입니다."""
    # 표를 만들고 칸(column)의 제목을 정합니다.
    table = Table(title=title)
    table.add_column("번호", justify="right")  # 숫자는 오른쪽 정렬
    table.add_column("상태", justify="center")  # 상태는 가운데 정렬
    table.add_column("할 일")

    for number, todo in rows:
        # [green]...[/green]처럼 대괄호 표시로 글자색을 정합니다. (rich의 마크업(markup) 문법)
        if todo["done"]:
            status = "[green]완료[/green]"
        else:
            status = "[yellow]미완료[/yellow]"
        # 표에 한 줄(row)을 추가합니다. 칸에는 글자(str)만 넣을 수 있어 번호를 str로 바꿉니다.
        # 제목은 Text로 감싸서, 제목 안의 [대괄호]가 색상 표시로 잘못 읽히지 않게 합니다.
        table.add_row(str(number), status, Text(todo["title"]))

    console.print(table)


def ask_number(todos):
    """사용자에게 할 일 번호를 물어보고, 올바르면 목록의 위치(0부터 시작)를 돌려줍니다.
    잘못된 입력이면 None을 돌려줍니다."""
    if not todos:
        print("할 일이 없습니다.")
        return None
    show_todos(todos)
    text = input("번호를 입력하세요: ").strip()
    # 숫자가 아닌 글자를 입력한 경우
    if not text.isdigit():
        print("숫자를 입력해 주세요.")
        return None
    number = int(text)
    # 목록에 없는 번호를 입력한 경우
    if number < 1 or number > len(todos):
        print("없는 번호입니다.")
        return None
    # 사용자는 1부터 세지만, 파이썬 리스트는 0부터 셉니다.
    return number - 1


def add_todo(todos):
    """새 할 일을 추가합니다."""
    title = input("할 일 제목: ").strip()
    if not title:
        print("제목이 비어 있습니다.")
        return
    # 할 일 하나는 제목(title)과 완료 여부(done)를 가진 딕셔너리(dictionary)입니다.
    todos.append({"title": title, "done": False})
    save_todos(todos)  # 바뀐 목록을 바로 저장합니다.
    print(f"'{title}'을(를) 추가했습니다.")


def complete_todo(todos):
    """선택한 할 일을 완료로 표시합니다."""
    index = ask_number(todos)
    if index is None:
        return
    todos[index]["done"] = True
    save_todos(todos)  # 바뀐 목록을 바로 저장합니다.
    print(f"'{todos[index]['title']}'을(를) 완료했습니다.")


def delete_todo(todos):
    """선택한 할 일을 목록에서 지웁니다."""
    index = ask_number(todos)
    if index is None:
        return
    # pop은 목록에서 꺼내면서 지우고, 지운 항목을 돌려줍니다.
    removed = todos.pop(index)
    save_todos(todos)  # 바뀐 목록을 바로 저장합니다.
    print(f"'{removed['title']}'을(를) 삭제했습니다.")


def search_todos(todos):
    """검색어가 제목에 들어간 할 일만 골라서 보여 줍니다."""
    keyword = input("검색어: ").strip()
    if not keyword:
        print("검색어가 비어 있습니다.")
        return
    # casefold()는 영어 대소문자를 구분하지 않고 비교하게 해 줍니다. (예: "Milk"와 "milk")
    # 번호는 원래 목록의 번호를 그대로 써서, 결과를 보고 바로 완료/삭제할 수 있게 합니다.
    matches = [
        (number, todo)
        for number, todo in enumerate(todos, start=1)
        if keyword.casefold() in todo["title"].casefold()
    ]
    if not matches:
        # Text로 감싸서 검색어 안의 [대괄호]가 색상 표시로 잘못 읽히지 않게 합니다.
        console.print(Text(f"'{keyword}'이(가) 들어간 할 일이 없습니다."))
        return
    print_table(matches, Text(f"검색 결과: '{keyword}' ({len(matches)}개)"))


def main():
    # 시작할 때 파일에서 할 일 목록을 불러옵니다. (파일이 없으면 빈 목록)
    todos = load_todos()

    # 5번(종료)을 고를 때까지 계속 반복합니다.
    while True:
        print()
        print("===== 할 일 관리 =====")
        print("1. 목록 보기  2. 추가  3. 완료  4. 삭제  5. 종료  6. 검색")
        choice = input("메뉴를 선택하세요: ").strip()

        if choice == "1":
            show_todos(todos)
        elif choice == "2":
            add_todo(todos)
        elif choice == "3":
            complete_todo(todos)
        elif choice == "4":
            delete_todo(todos)
        elif choice == "5":
            print("프로그램을 종료합니다.")
            break  # while 반복을 빠져나갑니다.
        elif choice == "6":
            search_todos(todos)
        else:
            print("1~6 중에서 골라 주세요.")


# 이 파일을 직접 실행했을 때만 main()을 호출합니다.
if __name__ == "__main__":
    main()
