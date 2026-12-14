# 프로젝트 목적
작은 할 일 프로그램으로 상태와 검증을 연습한다.

# 작업 기준
- 변경 전에 기존 파일과 실행 방법을 확인한다.
- 새 동작은 재현 가능한 검사로 확인한다.
- 실행하지 않은 검사를 통과했다고 쓰지 않는다.
- 기존 사용자의 변경을 지우지 않는다.
- 판단이 필요한 코딩 표준은 `CODING_STANDARDS.md`를 따른다.

## Git 규칙
- 커밋 메시지와 PR 제목·본문은 한국어로 작성한다.
- 커밋 메시지는 `feat: 로그인 API 추가`처럼 타입 접두사(feat, fix, refactor 등)를 붙인다.
- PR 본문에는 변경 내용과 테스트 방법을 적는다.
- PR을 올린 뒤에는 먼저 코드 리뷰를 PR에 코멘트로 남기고, 그다음에 지적된 내용을 수정한다. 머지 전에 미리 리뷰해서 고쳐놓고 그 결과만 보고하지 않는다 — PR의 리뷰 코멘트가 실제로는 이미 끝난 일의 사후 보고가 되지 않도록 한다.

# 검사
- `python3 -m unittest test_todo.py` — 핵심 로직 동작 검증 (대상은 test_todo.py 참고)
- `ruff check .` — 정적 분석
- 수동 확인: `python3 todo.py` 실행 후 `add`, `done`, `list`, `list --all` 입력해 동작 확인
- 수동 확인: `add`로 항목을 추가한 뒤 `quit`으로 종료하고 `python3 todo.py`를 다시 실행해, `list --all`에 방금 추가한 항목과 `done` 상태가 그대로 유지되는지 확인 (재시작 후 영속성 확인)

## Agent skills

### Issue tracker

Issues are tracked as GitHub Issues in `jerrytrap/claude-practice` via the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Domain docs

Single-context layout (`GLOSSARY.md` + `docs/adr/` at repo root, created lazily when needed). See `docs/agents/domain.md`.