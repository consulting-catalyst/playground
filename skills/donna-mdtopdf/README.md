# donna-mdtopdf

> 마크다운 묶음 → **GitHub 스타일 PDF** → zip. *(Donna 시리즈)*

여러 개의 `.md`(강의 교안·가이드·문서)를 **GitHub 마크다운 CSS** 그대로 PDF로 굽고, 한 번에 zip으로 묶어 줍니다. 예전에 VS Code **"Markdown PDF"** 익스텐션에 github-markdown CSS를 먹여 손으로 하던 작업을, CLI 한 줄로 재현합니다.

```
markdown → HTML(github CSS 주입) → 헤드리스 Chrome --print-to-pdf → zip
```

## 사용법

```bash
# 폴더의 모든 .md → ./<folder>-pdf/*.pdf + ./<folder>-pdf.zip
python3 scripts/md2pdf.py --src ./lecture --zip

# 출력 폴더/zip 이름 지정, 하위 폴더 포함
python3 scripts/md2pdf.py --src ./docs --out ./out --zip docs.zip --recursive
```

| 옵션 | 기본값 | 설명 |
|------|--------|------|
| `--src` | `.` | `.md`가 든 폴더 |
| `--out` | `<src>-pdf` | PDF 출력 폴더 |
| `--zip [NAME]` | (안 만듦) | zip도 생성 |
| `--recursive` | off | 하위 폴더까지 |
| `--css` | 번들 `assets/github-markdown.css` | CSS 교체 |
| `--chrome` | 자동 탐지 | Chrome/Chromium/Edge 경로 |

## 필요 환경

- `python3` + `markdown`(없으면 자동 설치 시도, zscaler-safe)
- Google Chrome / Chromium / Microsoft Edge

## 특징

- **한글 파일명 보존**(zip UTF-8 플래그) · **한글 폰트 임베드**(두부 없음)
- GitHub와 동일한 룩(인용구·표·`code` 칩·이모지·링크), 라이트 테마
- Claude Code에선 **첫 실행부터 sandbox-off**(`dangerouslyDisableSandbox: true`)로 돌립니다 — 헤드리스 Chrome가 프로필·소켓·crashpad 디렉터리를 만들어야 하는데 샌드박스가 막기 때문. 깜빡하면 스크립트가 감지해 안내를 출력합니다. 일반 터미널은 무관.

설계 배경·함정은 [`references/NOTES.md`](references/NOTES.md), 스킬 정의는 [`SKILL.md`](SKILL.md).
