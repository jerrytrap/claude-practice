# 프로젝트 목적
작은 할 일 프로그램으로 상태와 검증을 연습한다.

# 작업 기준
- 변경 전에 기존 파일과 실행 방법을 확인한다.
- 새 동작은 재현 가능한 검사로 확인한다.
- 실행하지 않은 검사를 통과했다고 쓰지 않는다.
- 기존 사용자의 변경을 지우지 않는다.

# 검사
- `python3 -m unittest test_todo.py` — add_item/mark_done/list_items 동작 검증
- 수동 확인: `python3 todo.py` 실행 후 `add`, `done`, `list`, `list --all` 입력해 동작 확인