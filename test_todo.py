import unittest

from todo import COMMAND_HANDLERS, add_item, handle_add, list_items, mark_done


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
        items = []

        handle_add(items, "   ")

        self.assertEqual(items, [])

    def test_command_handlers_cover_expected_commands(self):
        self.assertEqual(set(COMMAND_HANDLERS.keys()), {"add", "done", "list"})


if __name__ == "__main__":
    unittest.main()
