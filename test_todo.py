import json
import os
import tempfile
import unittest

from todo import (
    COMMAND_HANDLERS,
    add_item,
    handle_add,
    handle_done,
    handle_list,
    list_items,
    load_items,
    mark_done,
    save_items,
)


class TodoTest(unittest.TestCase):
    def test_add_item_assigns_sequential_ids(self):
        items = []
        first = add_item(items, "A")
        second = add_item(items, "B")
        self.assertEqual(first["id"], 1)
        self.assertEqual(second["id"], 2)

    def test_list_items_excludes_done_by_default(self):
        items = []
        add_item(items, "A")
        add_item(items, "B")
        mark_done(items, 1)

        visible = list_items(items)

        self.assertEqual([i["text"] for i in visible], ["B"])

    def test_list_items_all_includes_done(self):
        items = []
        add_item(items, "A")
        add_item(items, "B")
        mark_done(items, 1)

        visible = list_items(items, show_all=True)

        self.assertEqual([i["text"] for i in visible], ["A", "B"])

    def test_mark_done_unknown_id_returns_none(self):
        items = []
        add_item(items, "A")

        self.assertIsNone(mark_done(items, 99))

    def test_add_item_ignores_whitespace_only_text(self):
        items = []

        add_item(items, "   ")

        self.assertEqual(items, [])

    def test_add_item_still_adds_normal_text(self):
        items = []

        add_item(items, "정상 입력")

        self.assertEqual([i["text"] for i in items], ["정상 입력"])

    def test_add_item_strips_surrounding_whitespace(self):
        items = []

        add_item(items, "  우유 사기  ")

        self.assertEqual([i["text"] for i in items], ["우유 사기"])

    def test_handle_add_ignores_whitespace_only_arg(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, "todo.json")
            items = []

            handle_add(items, "   ", path)

            self.assertEqual(items, [])

    def test_command_handlers_cover_expected_commands(self):
        self.assertEqual(set(COMMAND_HANDLERS.keys()), {"add", "done", "list"})

    def test_load_items_returns_empty_list_when_file_missing(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, "todo.json")

            self.assertEqual(load_items(path), [])

    def test_load_items_raises_value_error_on_invalid_json(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, "todo.json")
            with open(path, "w", encoding="utf-8") as f:
                f.write("{ 이건 올바른 JSON이 아님")

            with self.assertRaises(ValueError):
                load_items(path)

    def test_load_items_raises_value_error_when_not_a_list(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, "todo.json")
            with open(path, "w", encoding="utf-8") as f:
                json.dump({"id": 1, "text": "우유 사기", "done": False}, f)

            with self.assertRaises(ValueError):
                load_items(path)

    def test_load_items_raises_value_error_when_item_missing_required_key(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, "todo.json")
            with open(path, "w", encoding="utf-8") as f:
                json.dump([{"id": 1, "text": "우유 사기"}], f)

            with self.assertRaises(ValueError):
                load_items(path)

    def test_load_items_raises_value_error_when_done_is_not_bool(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, "todo.json")
            with open(path, "w", encoding="utf-8") as f:
                json.dump([{"id": 1, "text": "우유 사기", "done": "false"}], f)

            with self.assertRaises(ValueError):
                load_items(path)

    def test_save_items_then_load_items_round_trips(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, "todo.json")
            items = [{"id": 1, "text": "우유 사기", "done": False}]

            save_items(path, items)

            self.assertEqual(load_items(path), items)

    def test_save_items_writes_korean_text_without_unicode_escapes(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, "todo.json")
            items = [{"id": 1, "text": "우유 사기", "done": False}]

            save_items(path, items)

            with open(path, "r", encoding="utf-8") as f:
                raw = f.read()

            self.assertIn("우유 사기", raw)
            self.assertNotIn("\\u", raw)

    def test_handle_add_success_saves_to_path(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, "todo.json")
            items = []

            handle_add(items, "우유 사기", path)

            self.assertEqual(load_items(path), items)

    def test_handle_add_failure_does_not_create_file(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, "todo.json")
            items = []

            handle_add(items, "   ", path)

            self.assertFalse(os.path.exists(path))

    def test_handle_done_success_saves_to_path(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, "todo.json")
            items = []
            add_item(items, "우유 사기")

            handle_done(items, "1", path)

            self.assertEqual(load_items(path), items)
            self.assertTrue(load_items(path)[0]["done"])

    def test_handle_done_unknown_id_does_not_rewrite_file(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, "todo.json")
            items = []
            add_item(items, "우유 사기")
            save_items(path, items)
            before = load_items(path)

            handle_done(items, "99", path)

            self.assertEqual(load_items(path), before)

    def test_handle_list_does_not_write_file(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = os.path.join(tmp_dir, "todo.json")
            items = []
            add_item(items, "우유 사기")

            handle_list(items, "--all", path)

            self.assertFalse(os.path.exists(path))


if __name__ == "__main__":
    unittest.main()
