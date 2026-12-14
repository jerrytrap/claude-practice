"""todo.json에 저장/로드되는 간단한 할 일 목록."""

import json
import os
import sys

DEFAULT_PATH = "todo.json"


def load_items(path):
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise ValueError(f"{path}의 형식이 올바르지 않습니다: 항목 목록이어야 합니다")
    required_keys = {"id", "text", "done"}
    for item in data:
        if not isinstance(item, dict) or not required_keys.issubset(item.keys()):
            raise ValueError(
                f"{path}의 형식이 올바르지 않습니다: 각 항목은 id/text/done을 모두 가져야 합니다"
            )
        if (
            not isinstance(item["id"], int)
            or isinstance(item["id"], bool)
            or not isinstance(item["text"], str)
            or not isinstance(item["done"], bool)
        ):
            raise ValueError(
                f"{path}의 형식이 올바르지 않습니다: id는 정수, text는 문자열, done은 불리언이어야 합니다"
            )
    return data


def save_items(path, items):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)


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


def handle_add(items, arg, path):
    item = add_item(items, arg)
    if item is None:
        print("사용법: add <내용>")
        return
    save_items(path, items)
    print(f"추가됨: {format_item(item)}")


def handle_done(items, arg, path):
    if not arg.isdigit():
        print("사용법: done <id>(정수)")
        return
    item = mark_done(items, int(arg))
    if item is None:
        print(f"id {arg} 항목을 찾을 수 없습니다")
        return
    save_items(path, items)
    print(f"완료 처리됨: {format_item(item)}")


def handle_list(items, arg, path):
    show_all = arg.strip() == "--all"
    print_items(list_items(items, show_all=show_all))


COMMAND_HANDLERS = {
    "add": handle_add,
    "done": handle_done,
    "list": handle_list,
}


def run():
    try:
        items = load_items(DEFAULT_PATH)
    except ValueError as e:
        print(f"오류: {e}", file=sys.stderr)
        sys.exit(1)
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

        if raw_cmd in ("quit", "exit"):
            break

        handler = COMMAND_HANDLERS.get(raw_cmd)
        if handler is None:
            print("알 수 없는 명령입니다. add / done / list / quit 중 하나를 입력하세요")
        else:
            handler(items, arg, DEFAULT_PATH)


if __name__ == "__main__":
    run()
