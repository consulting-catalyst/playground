---
name: donna-mdtopdf
description: 마크다운 파일 묶음을 GitHub 마크다운 CSS 스타일 그대로 PDF로 변환하고 zip으로 묶는다(헤드리스 Chrome 렌더링). VS Code "Markdown PDF" 익스텐션 + github-markdown CSS 워크플로우를 CLI로 재현하며, 한글(비-ASCII) 파일명도 zip 안까지 보존한다. Use when 사용자가 .md 교안/가이드/문서를 PDF로 "구워"/변환하거나, "markdown to pdf", "md PDF로", "깃헙 스타일 PDF", 여러 마크다운을 PDF zip으로 묶어 달라고 할 때.
license: MIT
metadata:
  category: docs
  locale: ko-KR
  phase: v1
  requires:
    - python3 (+ `markdown` pip 패키지 — 없으면 자동 설치 시도)
    - Google Chrome / Chromium / Microsoft Edge (헤드리스 print-to-pdf)
---

# donna-mdtopdf

폴더 안의 모든 `*.md`를 **GitHub 마크다운 CSS** 스타일로 렌더링해 PDF로 굽고, 선택적으로 하나의 zip으로 묶는다. 파이프라인은 이전에 손으로 하던 작업 그대로다:

> `markdown` → HTML(github-markdown CSS 주입) → **Chromium `--print-to-pdf`** → zip

## Quick start

```bash
# 폴더의 모든 .md → ./<folder>-pdf/*.pdf + ./<folder>-pdf.zip
python3 scripts/md2pdf.py --src ./lecture --zip
```

이게 전부다. 출력은 `lecture/`와 나란히 `lecture-pdf/`(개별 PDF)와 `lecture-pdf.zip`이 생긴다.

## Claude Code에서 (먼저 읽기)

헤드리스 Chrome 렌더 단계는 **샌드박스 안에서 돌지 않는다**. Chrome가 기본 프로필·crashpad·소켓 디렉터리를 샌드박스가 막는 위치에 만들기 때문(`Operation not permitted` / `Failed to create socket directory`). `--user-data-dir`로 우회하면 `--headless=new`가 종료를 안 해 멈추므로(아래 함정) 쓰지 않는다.

→ **`md2pdf.py`는 첫 시도부터 sandbox-off로 실행한다** (`dangerouslyDisableSandbox: true`). 샌드박스로 한 번 시도해 실패를 확인하는 왕복은 불필요하다. 혹시 깜빡하고 샌드박스로 돌리면, 스크립트가 그 상황을 감지해 "sandbox-off로 재실행하라"는 안내를 출력하고 멈춘다. 일반 터미널·스케줄러에선 무관.

> **단일 `.md` 하나만 변환할 때**: 이 스크립트는 폴더 단위(`--src` 안의 모든 `*.md`)로 동작한다. 한 파일만 굽고 싶으면 그 파일 하나만 든 폴더를 만들어 `--src`로 가리킨다(원하는 출력 이름으로 그 폴더 안에 복사해두면 PDF도 그 이름으로 나온다). `--zip`을 빼면 zip은 안 만든다.

## Options

| 옵션 | 설명 |
|------|------|
| `--src DIR` | `.md`가 든 폴더 (기본: 현재 폴더) |
| `--out DIR` | PDF 출력 폴더 (기본: `<src>-pdf`) |
| `--zip [NAME]` | zip도 생성. 이름 생략 시 `<out>.zip` |
| `--recursive` | 하위 폴더까지 (트리 구조 유지) |
| `--css PATH` | CSS 교체 (기본: 번들된 `assets/github-markdown.css`) |
| `--chrome PATH` | Chrome/Chromium/Edge 경로 (기본: 자동 탐지) |

파일 정렬은 이름순(`00…`, `01…`, … 그다음 `README`)이라 챕터 순서가 자연히 맞는다.

## 동작 / 검증 포인트

- **한글 파일명**: zip 엔트리에 UTF-8 플래그가 설정돼 `unzip`·macOS Finder 모두 한글이 깨지지 않는다.
- **한글 폰트**: 시스템 폰트(macOS AppleSDGothicNeo 등)가 PDF에 임베드된다 — 두부(□) 안 생김.
- **스타일**: 라이트 테마, 인용구 좌측 보더, `inline code` 칩, 표, 이모지, 파란 링크 — GitHub와 동일한 룩.
- 코드 블록은 GitHub CSS 자체의 박스 스타일(모노크롬)로 렌더(별도 신택스 하이라이트 JS 없음).

## 흔한 문제

- **Claude Code 샌드박스**: 헤드리스 Chrome가 crashpad/소켓 디렉터리를 만들어야 해서 샌드박스가 막는다(`Operation not permitted`, `Failed to create socket directory`). → 위 [Claude Code에서 (먼저 읽기)](#claude-code에서-먼저-읽기) 참고. 첫 시도부터 sandbox-off로 실행하면 된다.
- **`markdown` 미설치**: 스크립트가 zscaler-safe 플래그(`--trusted-host pypi.org files.pythonhosted.org`)로 자동 `pip install` 시도. 막히면 수동 설치.
- **Chrome 못 찾음**: `--chrome /path/to/chrome` 로 직접 지정.
- **PDF가 안 생기고 멈춤**: `--headless=new`에 `--user-data-dir`를 함께 주면 Chrome가 종료를 안 해 멈춘다 — 이 스크립트는 의도적으로 user-data-dir를 쓰지 않는다(고치지 말 것).

상세 배경은 [references/NOTES.md](references/NOTES.md).
