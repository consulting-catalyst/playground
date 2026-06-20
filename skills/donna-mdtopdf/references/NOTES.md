# donna-mdtopdf — 설계 노트

## 무엇을 재현하나

원래 워크플로우는 VS Code **"Markdown PDF"(yzane.markdown-pdf)** 익스텐션에 GitHub 마크다운 CSS를 먹여 `.md`를 PDF로 굽는 것이었다. 그 익스텐션은 VS Code 안에서만 도는 GUI 도구라 CLI/에이전트에서 직접 트리거할 수 없다. 이 스킬은 같은 결과(GitHub CSS + Chromium 렌더 PDF)를 헤드리스 Chrome로 재현한다.

- 익스텐션 산출물 메타데이터: `Producer: Skia/PDF m80`(익스텐션 내장 옛 Chromium).
- 이 스킬 산출물: `Producer: Skia/PDF m1xx`(시스템 Chrome). 외형은 사실상 동일.

## 파이프라인

1. `markdown`(python) 로 `.md` → HTML. 확장: `fenced_code, tables, sane_lists, attr_list, def_list, footnotes, md_in_html, toc`.
2. HTML에 번들 `assets/github-markdown.css`를 인라인 주입(이 CSS는 `body`를 타겟 — 익스텐션이 쓰던 변형). + 인쇄용 `@page`(A4, 18mm/16mm 여백), 라이트 강제, `break-inside:avoid` 등.
3. Google Chrome `--headless=new --no-pdf-header-footer --print-to-pdf` 로 PDF 출력.
4. (옵션) Python `zipfile`로 묶음 — 비-ASCII 파일명에 UTF-8 플래그(0x800) 자동 설정.

## 결정/함정 (실측)

- **`--user-data-dir` 쓰지 말 것**: `--headless=new` + 실제 user-data-dir면 Chrome가 PDF를 다 쓰고도 종료하지 않아 다음 파일에서 멈춘다(영구 브라우저 세션처럼 동작). user-data-dir 없는 ephemeral 헤드리스 프로파일은 깔끔히 종료하고, 사용자가 열어둔 Chrome와도 충돌하지 않는다. 안전망으로 호출당 120s 타임아웃(타임아웃이어도 PDF가 있으면 성공 처리).
- **샌드박스(Claude Code)**: 헤드리스 Chrome는 프로필·crashpad·소켓 디렉터리 생성이 필요해 샌드박스에서 `Operation not permitted`/`Failed to create socket directory`로 죽는다. **첫 시도부터 sandbox-off**(`dangerouslyDisableSandbox: true`)로 실행한다 — 샌드박스로 한 번 시도→실패→재시도하는 왕복은 불필요. `render_pdf()`는 Chrome stderr를 캡처해 이 패턴이면 raw 트레이스백 대신 "sandbox-off로 재실행하라"는 안내를 내고 종료한다(`SANDBOX_HINTS`). 샌드박스 회피용으로 `--user-data-dir`를 붙이면 안 된다(위 함정: `--headless=new`가 멈춤). (일반 터미널/스케줄러에선 무관.)
- **zip 인코딩**: macOS Info-ZIP `zip`은 `unzip -l` 목록에서 한글이 깨져 보일 수 있다(표시 문제). Python `zipfile`은 UTF-8 플래그를 세팅해 `unzip`·Finder 모두 정상. 그래서 `ditto`/`zip` 대신 `zipfile` 사용.
- **코드 하이라이트 없음**: github-markdown CSS 파일 자체는 신택스 토큰을 칠하지 않는다(GitHub는 별도 JS). 그래서 코드는 박스 처리된 모노크롬 — "순수 CSS" 결과와 일치.

## Chrome 자동 탐지 순서

macOS Chrome → Chromium → Edge → Windows Chrome(여러 경로) → Edge → `%LOCALAPPDATA%` Chrome → PATH의 `google-chrome/chromium/chrome/msedge` 등. 모두 실패 시 `--chrome`로 지정.
