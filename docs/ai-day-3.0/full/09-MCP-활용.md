# 09. MCP 활용 🔌

> 한 줄 요약: MCP(Model Context Protocol)로 클로드에 브라우저, 문서 검색, UI 라이브러리 등 외부 도구를 연결하면 할 수 있는 일이 크게 늘어납니다.

## 🎯 학습 목표
- MCP가 무엇이고 왜 필요한지 이해한다.
- `claude mcp add` 명령으로 MCP 서버를 설치할 수 있다.
- Context7, Playwright, Sequential thinking, Shadcn 4개 서버를 실제로 설치해본다.
- `.mcp.json` 파일 구조를 이해하고 팀과 공유할 수 있다.

---

## MCP란?

**MCP(Model Context Protocol)** 는 클로드(AI)와 외부 도구·데이터 소스를 연결하는 표준 프로토콜입니다.

비유로 이해하면 쉽습니다.

### MCP vs MCP 서버 구분

| 구분 | 설명 | 비유 |
|------|------|------|
| MCP | Claude가 외부와 소통하는 규칙/약속 | USB 규격 |
| MCP 서버 | 그 규칙을 따라 만든 실제 프로그램 | USB 마우스, 키보드, 웹캠 |

USB 포트(MCP)가 있으면 어떤 USB 장치(MCP 서버)든 꽂을 수 있듯이, MCP가 있으면 다양한 외부 도구를 클로드에 연결할 수 있습니다.

**MCP 없이 클로드는?**
- 자신이 학습한 지식 + 지금 대화 컨텍스트만 활용
- 최신 라이브러리 문서를 모름 (학습 데이터가 오래됐을 수 있음)
- 브라우저를 직접 열어서 스크린샷을 찍을 수 없음

**MCP 서버를 연결하면?**
- Context7: 최신 공식 문서를 실시간 검색
- Playwright: 실제 브라우저를 자동 조작, 스크린샷 촬영
- Sequential thinking: 복잡한 문제를 단계별로 체계적으로 분석
- Shadcn: shadcn/ui 컴포넌트 코드를 바로 생성

---

## 설치 방법: `claude mcp add`

MCP 서버는 터미널에서 `claude mcp add` 명령으로 설치합니다. `--scope project`를 붙이면 현재 프로젝트의 `.mcp.json` 파일에 저장되어 팀과 공유할 수 있습니다.

### MCP 관련 명령어

| 명령어 | 기능 |
|--------|------|
| `claude mcp add` | MCP 서버 추가 |
| `claude mcp list` | 설치된 MCP 목록 확인 |
| `claude mcp remove 서버명` | MCP 서버 제거 |
| `/mcp` | Claude Code 내에서 MCP 상태 확인 |
| `/context` | MCP 토큰 사용량 확인 |

---

## 4가지 MCP 서버 설치 예시

아래 명령들은 강의 원자료에서 그대로 가져온 명령입니다. 복사해서 그대로 터미널에 붙여넣으면 됩니다.

### 1. Context7 — 최신 공식 문서 검색

Next.js, React 등 최신 버전 문서를 실시간으로 검색해줍니다. "이 라이브러리 사용법 알려줘"라고 하면 오래된 학습 데이터가 아닌 최신 공식 문서 기반으로 답합니다.

```bash
claude mcp add --transport http context7 https://mcp.context7.com/mcp --scope project
```

### 2. Playwright — 브라우저 자동화

실제 Chrome 브라우저를 클로드가 직접 열고, 클릭하고, 스크린샷을 찍게 합니다. [07장의 UI 반복 개선 워크플로우](./07-멘탈모델과-개발워크플로우.md)에 필수적입니다.

```bash
claude mcp add playwright npx @playwright/mcp@latest --scope project
```

### 3. Sequential Thinking — 단계별 분석

복잡한 문제를 구조적으로 단계 분해하여 분석하는 서버입니다. 아키텍처 설계나 어려운 버그 분석 시 유용합니다.

```bash
claude mcp add sequential-thinking --scope project -- npx -y @modelcontextprotocol/server-sequential-thinking
```

### 4. Shadcn — UI 컴포넌트 생성

shadcn/ui의 최신 컴포넌트 코드를 바로 생성해줍니다. "Button 컴포넌트 만들어줘"라고 하면 shadcn/ui 문서 기반으로 정확한 코드를 줍니다.

```bash
npx shadcn@latest mcp init --client claude
```

> 📌 **버전 안내:** 위 명령어는 원자료 기준입니다. MCP 서버도 업데이트되므로 설치가 안 되면 각 서버의 공식 문서를 확인하세요.

---

## scope(범위) 개념

`--scope project`를 붙이느냐 아니냐에 따라 설정 파일 위치가 달라집니다.

### MCP scope 옵션

| 옵션 | 설정 파일 | 사용 범위 |
|------|-----------|-----------|
| `--scope local` (기본값) | `~/.claude.json` | 현재 프로젝트만, 나만 사용 |
| `--scope project` | `.mcp.json` | 현재 프로젝트만, 팀과 공유 가능 |
| `--scope user` | `~/.claude.json` | 모든 프로젝트 |

**팀 프로젝트라면 `--scope project`** 를 사용해서 `.mcp.json`을 Git에 커밋하세요. 팀원이 `git pull` 하면 같은 MCP 서버 설정이 자동 적용됩니다.

---

## `.mcp.json` 설정 파일 예시

`claude mcp add --scope project` 명령을 여러 번 실행하면 프로젝트 루트에 `.mcp.json`이 자동 생성됩니다. 직접 작성하거나 편집하고 싶다면 아래 형식을 참고하세요.

아래는 강의 원자료의 `.mcp.json` 예시입니다.

```json
{
  "mcpServers": {
    "playwright": {
      "type": "stdio",
      "command": "npx",
      "args": ["@playwright/mcp@latest"],
      "env": {}
    },
    "context7": {
      "type": "http",
      "url": "https://mcp.context7.com/mcp"
    },
    "sequential-thinking": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-sequential-thinking"]
    },
    "shadcn": {
      "command": "npx",
      "args": ["shadcn@latest", "mcp"]
    }
  }
```

> ⚠️ Context7는 `"type": "http"` (HTTP 전송)를 사용하고, 나머지는 `"type": "stdio"` (표준 입출력)를 사용합니다. 헷갈리면 `claude mcp add` 명령으로 자동 생성된 파일을 참고하세요.

### Windows 환경에서 Context7 설정 예시

Windows에서는 `cmd`를 통해 `npx`를 실행해야 할 수 있습니다.

```json
{
  "mcpServers": {
    "context7": {
      "type": "stdio",
      "command": "cmd",
      "args": [
        "/c",
        "npx",
        "-y",
        "@upstash/context7-mcp",
        "--api-key",
        "발급받은 API 키"
      ],
      "env": {}
    }
  }
}
```

---

## MCP 상태 확인

설치 후 클로드 코드 안에서 `/mcp` 또는 `/status`로 연결 상태를 확인할 수 있습니다.

```shell
/mcp
```

연결된 서버 목록과 각 서버의 정상 작동 여부(✓ 표시)가 표시됩니다.

---

## MCP 서버 모음 사이트

직접 MCP 서버를 찾아보고 싶다면 아래 사이트들을 활용하세요.

| 사이트 | 설명 |
|--------|------|
| [Smithery](https://smithery.ai/) | 검색 및 설치 가이드 제공, 가장 접근하기 쉬움 |
| [modelcontextprotocol/servers (GitHub)](https://github.com/modelcontextprotocol/servers) | Anthropic 공식 제공 서버 모음 |
| [MCP Server Hub](https://mcpserverhub.com/) | 검색 및 탐색 플랫폼 |
| [Glama MCP Directory](https://glama.ai/mcp/servers) | 카테고리별 정리 |

---

## ⚠️ 자주 하는 실수

- **설치 명령 실행 위치가 틀림** — `claude mcp add`는 터미널에서 실행합니다(클로드 코드 세션 안이 아니라). 단, Shadcn의 `npx shadcn@latest mcp init`는 터미널에서 실행합니다.
- **Node.js가 설치 안 돼있음** — 대부분의 MCP 서버는 `npx`를 사용하므로 Node.js가 필요합니다. [02장 개발환경 설치](./02-개발환경-설치.md)를 참고하세요.
- **scope를 안 붙임** — `--scope project` 없이 설치하면 팀원 컴퓨터에는 적용되지 않습니다.
- **버전 오류** — MCP 서버 패키지는 자주 업데이트됩니다. 에러가 나면 공식 GitHub에서 최신 명령어를 확인하세요.

## ✅ 체크리스트
- [ ] Context7 MCP 서버를 `--scope project`로 설치했다.
- [ ] Playwright MCP 서버를 설치해서 스크린샷 기능을 쓸 수 있다.
- [ ] `/mcp`로 서버 연결 상태를 확인했다.
- [ ] `.mcp.json` 파일이 프로젝트에 생성됐다.

## 📚 참고 링크
- [[공식문서] 클로드 코드 MCP 활용](https://docs.claude.com/ko/docs/claude-code/mcp)
- [[MCP] Context7 MCP Server](https://context7.com/)
- [[GitHub] Context7](https://github.com/upstash/context7#installation)
- [[GitHub] Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [[GitHub] Sequential thinking](https://github.com/modelcontextprotocol/servers/tree/main/src/sequentialthinking)
- [[공식문서] ShadcnUI MCP](https://ui.shadcn.com/docs/mcp)
- [Smithery (MCP 서버 검색)](https://smithery.ai/)
- [Model Context Protocol Servers GitHub](https://github.com/modelcontextprotocol/servers)
- [[유튜브] MCP Claude Desktop, Cursor AI 활용](https://youtu.be/WOsbt3eYUDQ)

## ➡️ 다음 챕터
- [10. 출력 스타일과 상태 표시줄](./10-출력스타일과-상태표시줄.md) — 클로드의 응답 방식을 나만의 스타일로 바꾸는 방법.
