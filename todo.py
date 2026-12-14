"""프로그램 실행 중에만 유지되는 간단한 할 일 목록. 종료하면 항목은 사라진다."""

from enum import Enum


class Command(Enum):
    ADD = "add"
    DONE = "done"
    LIST = "list"
    QUIT = "quit"

    @classmethod
    def from_str(cls, text):
        if text in ("quit", "exit"):
            return cls.QUIT
        try:
            return cls(text)
        except ValueError:
            return None


def add_item(items, text):
    text = text.strip()
    if not text:
        return None
    new_id = len(items) + 1
    item = {"id": new_id, "text": text, "done": False}
    items.append(item)
    return item


def mark_done(items, item_id):
    for item in items:
        if item["id"] == item_id:
            item["done"] = True
            return item
    return None


def list_items(items, show_all=False):
    if show_all:
        return list(items)
    return [item for item in items if not item["done"]]


def format_item(item):
    mark = "x" if item["done"] else " "
    return f"[{mark}] {item['id']}. {item['text']}"


def print_items(items):
    if not items:
        print("(표시할 항목이 없습니다)")
        return
    for item in items:
        print(format_item(item))


def handle_add(items, arg):
    if not arg:
        print("사용법: add <내용>")
        return
    item = add_item(items, arg)
    print(f"추가됨: {format_item(item)}")


def handle_done(items, arg):
    if not arg.isdigit():
        print("사용법: done <id>(정수)")
        return
    item = mark_done(items, int(arg))
    if item is None:
        print(f"id {arg} 항목을 찾을 수 없습니다")
    else:
        print(f"완료 처리됨: {format_item(item)}")


def handle_list(items, arg):
    show_all = arg.strip() == "--all"
    print_items(list_items(items, show_all=show_all))


COMMAND_HANDLERS = {
    Command.ADD: handle_add,
    Command.DONE: handle_done,
    Command.LIST: handle_list,
}


def run():
    items = []
    print("명령: add <내용> / done <id> / list [--all] / quit")
    while True:
        try:
            line = input("> ").strip()
        except EOFError:
            break
        if not line:
            continue

        parts = line.split(maxsplit=1)
        raw_cmd = parts[0]
        arg = parts[1] if len(parts) > 1 else ""

        command = Command.from_str(raw_cmd)
        if command is None:
            print("알 수 없는 명령입니다. add / done / list / quit 중 하나를 입력하세요")
        elif command is Command.QUIT:
            break
        else:
            COMMAND_HANDLERS[command](items, arg)


if __name__ == "__main__":
    run()
