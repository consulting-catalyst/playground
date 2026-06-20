# 🛝 Playground

> **Where Taehyun Kim & Seokyu Hong (BCG Seoul) hijack their Saturdays — 10am to 6pm —**
> **to build skills, plugins, agents, and guidebooks nobody asked for.**
> *A madman's playground, committed to git.*

**김태현 · 홍석유**, 두 BCG 서울 오피스 사람이 토요일 10시부터 6시까지 — 아무도 시키지 않은 —
Claude 스킬·플러그인·에이전트·가이드북을 만드는 놀이터입니다. 그 결과물 중 **공개해도 되는 것들**을 여기에 모읍니다.

> 🔒 일부 스킬은 BCG 내부 업무용이라 **코드는 비공개**입니다. 어떤 스킬인지 알 수 있도록 **참고용 README만** 올려두었습니다.

---

## 🧩 공개 스킬

바로 가져다 쓸 수 있는, 코드까지 공개된 스킬입니다.

| skill | 설명 |
|-------|------|
| [`dart-analysis`](skills/dart-analysis/) | 한국 **DART(전자공시) Open API**로 상장사 재무제표를 가져와 수익성·성장성·안정성 표준 재무비율과 다년도 추이를 컨설팅식으로 해석. **단일 기업 딥다이브 + 경쟁사 비교**(순위·peer 통계, 사업보고서 기반 비용구조·사업부문 영업이익률 교차 비교), Excel 데이터팩(.xlsx, 차트 내장) 산출 |
| [`donna-mdtopdf`](skills/donna-mdtopdf/) | 마크다운 묶음(.md 교안·가이드·문서)을 **GitHub 마크다운 CSS 스타일 PDF**로 굽고 한 번에 **zip**으로 묶기. 헤드리스 Chrome 렌더로 VS Code "Markdown PDF" 워크플로우를 CLI로 재현, 한글 파일명·폰트 보존. *(Donna 시리즈)* |

## 🔒 비공개 스킬 (참고용 README만 공개)

BCG 내부 시스템·기밀 업무에 묶여 있어 코드는 공개하지 않고, "어떤 스킬인지"만 소개합니다.

| skill | 한 줄 소개 |
|-------|-----------|
| [`donna-timesheet`](skills/donna-timesheet/) | BCG **Time & Expense** 주간 타임시트를 로그인된 Chrome 세션 재사용으로 작성→검토→제출. *(Donna 시리즈)* |
| [`donna-dsmail`](skills/donna-dsmail/) | BCG **Design Studio 뷰티파이 신청 자동화**. 선착순 예약 메일·파일 송부 메일을 OWA 예약발송. *(Donna 시리즈)* |
| [`teatime`](skills/teatime/) | 중요 미팅(티타임) 전 **상대 맞춤 사전 브리핑**을 한 장으로. 제안/확대/아이스브레이커/재연결 4유형 |
| [`interview-notes`](skills/interview-notes/) | 인터뷰 녹취록(STT)을 **BCG 표준 인터뷰 노트**(.docx·.md·슬랙 불렛)로 정리 |

---

## ⚡ 플러그인으로 설치 (Donna 시리즈)

이 저장소는 **Claude Code 플러그인 마켓플레이스**(`catalyst-playground`)이기도 합니다.
git clone·심링크 없이 두 줄이면 끝, 업데이트도 `/plugin` 메뉴에서 클릭 한 번입니다.

```text
/plugin marketplace add consulting-catalyst/playground
/plugin install donna@catalyst-playground
```

**Donna**는 "말하지 않아도 알아서 해주는" 업무 어시스턴트 **시리즈 플러그인**입니다.
공개판에는 `donna-mdtopdf`가 수록돼 있고(앞으로 추가 예정), 설치 후엔 작업 맥락에 맞으면 Claude가 자동으로 부르거나 `/donna:donna-mdtopdf`처럼 `donna:<스킬명>`으로 직접 부를 수 있습니다.

> 마켓플레이스 플러그인은 `plugins/<플러그인>/`에 있고, 각 스킬은 `plugins/<플러그인>/skills/<스킬> → skills/<스킬>` 심링크로 정본을 가리킵니다(소스는 한 곳).

---

## 📚 docs — 가이드 & 교육 자료

| 폴더 | 내용 |
|------|------|
| [`docs/bcg-claude-guide/`](docs/bcg-claude-guide/) | **BCG Claude 가이드북** — *"왜 지금, 어떻게"* Claude를 일에 쓰는지에 대한 안내서 (한국어·영어) |
| [`docs/ai-day-3.0/`](docs/ai-day-3.0/) | **Claude Code 입문 강의 교안 (AI Day 3.0)** — 터미널이 처음인 입문자도 따라오는 17챕터 자습 교재 + 강의용 요약 슬라이드 |

---

## 📁 저장소 구조

```
playground/
├── README.md                # (이 파일)
├── .claude-plugin/
│   └── marketplace.json     # 플러그인 마켓플레이스 카탈로그 (catalyst-playground)
├── plugins/                 # 마켓플레이스로 배포하는 플러그인
│   └── donna/
│       ├── .claude-plugin/plugin.json
│       └── skills/<skill> -> ../../../skills/<skill>   # 심링크 (소스는 skills/)
├── skills/
│   └── <skill>/             # 1 skill = 1 독립 폴더
│       ├── SKILL.md         # 스킬 정의 (공개 스킬)
│       └── README.md        # 소개 (비공개 스킬은 README만)
└── docs/
    ├── bcg-claude-guide/    # 가이드북 (ko · en)
    └── ai-day-3.0/          # 강의 교안 (full · summary)
```

---

## 🚫 절대 커밋하지 말 것

이 저장소는 **공개**입니다. 아래는 `.gitignore`로 막아두었지만, 커밋 전 한 번 더 확인하세요.

| 항목 | 이유 |
|------|------|
| 클라이언트 기밀 자료 (실명 인터뷰 노트·미팅록·내부 데이터) | 외부 유출 시 중대한 문제 |
| 비공개 스킬의 소스 코드·내부 셀렉터·시스템 URL | 내부 업무용 — README 소개만 공개 |
| `.env`, `*.local`, `config.json` | 비밀키·개인 설정 |

> ⚠️ 예시 문서(`references/` 등)는 **반드시 가상의 익명 샘플**이어야 합니다.

---

<div align="center">

**🗂 Project Catalyst** — *BCG 한국 오피스가 다 같이 한 걸음 더.*
**김태현** · **홍석유**

</div>
