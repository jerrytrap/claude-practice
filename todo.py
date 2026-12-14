"""프로그램 실행 중에만 유지되는 간단한 할 일 목록. 종료하면 항목은 사라진다."""


def add_item(items, text):
    if not text.strip():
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
        cmd = parts[0]
        arg = parts[1] if len(parts) > 1 else ""

        if cmd in ("quit", "exit"):
            break
        elif cmd == "add":
            if not arg:
                print("사용법: add <내용>")
                continue
            item = add_item(items, arg)
            print(f"추가됨: {format_item(item)}")
        elif cmd == "done":
            if not arg.isdigit():
                print("사용법: done <id>(정수)")
                continue
            item = mark_done(items, int(arg))
            if item is None:
                print(f"id {arg} 항목을 찾을 수 없습니다")
            else:
                print(f"완료 처리됨: {format_item(item)}")
        elif cmd == "list":
            show_all = arg.strip() == "--all"
            print_items(list_items(items, show_all=show_all))
        else:
            print("알 수 없는 명령입니다. add / done / list / quit 중 하나를 입력하세요")


if __name__ == "__main__":
    run()
