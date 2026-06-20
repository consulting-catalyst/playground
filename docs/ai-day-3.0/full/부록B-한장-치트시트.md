# 부록 B. 한 장 치트시트

> 자주 쓰는 명령어·단축키·설정을 한곳에 모았습니다. 인쇄하거나 모니터 옆에 띄워두세요.

## ⌨️ 입력 모드 & 단축키

| 기호/키 | 기능 |
|---------|------|
| `@파일명` | 파일/폴더를 컨텍스트에 포함 |
| `!명령어` | 터미널(Bash) 명령어 직접 실행 |
| `ESC` 1번 | 현재 작업 중단 (세션 유지) |
| `ESC` 2번 | 이전 프롬프트로 돌아가 편집 |
| `Shift+Tab` | 권한 모드 전환 (acceptEdits → plan → default) |
| `Alt+M` (Win) | 권한 모드 전환 |

**줄바꿈:** `\ + Enter` 또는 `Ctrl+J` (모든 환경 작동) · macOS iTerm2 등은 `Shift+Enter`

**이미지 붙여넣기:** Windows `Win+Shift+S` 후 `Ctrl+V` · macOS `Cmd+Ctrl+Shift+4` 후 `Cmd+V`

## 🔪 슬래시 명령어 (자주 쓰는 것)

| 명령어 | 용도 |
|--------|------|
| `/init` | CLAUDE.md 생성·프로젝트 초기화 |
| `/clear` | 대화 기록 완전 삭제(새 시작) |
| `/compact [지시]` | 대화 요약 압축(컨텍스트 유지, 토큰 절약) |
| `/context` | 현재 컨텍스트에 뭐가 들었는지 확인 |
| `/resume` | 이전 세션 이어가기 |
| `/model` | 모델 선택/변경 |
| `/permissions` | 권한 규칙 관리 |
| `/memory` | CLAUDE.md 편집 |
| `/mcp` | MCP 서버 관리 |
| `/hooks` | 훅 설정 |
| `/agents` | 서브에이전트 관리 |
| `/output-style` | 출력 스타일 변경 |
| `/statusline` | 상태 표시줄 설정 |
| `/doctor` | 설치·설정 진단 |
| `/status` | 버전·모델·계정 상태 |
| `/cost` | 토큰 사용량·비용 |
| `/help` | 전체 명령어 도움말 |

> 토큰 절약 3종 세트: **`/clear`**(초기화) · **`/context`**(점검) · **`/compact`**(압축)

## 🧠 확장 사고 (think)

| 키워드 | 사고 깊이 | 언제 |
|--------|-----------|------|
| (없음) | 기본 | 단순 작업 |
| `think` | 기본+ | 일반적인 복잡 문제 |
| `think hard` | 중간 | 신중한 분석 필요 |
| `think harder` | 많음 | 매우 복잡 |
| `ultrathink` | 최대 | 극도로 복잡한 설계 |

## 🛡️ 권한 모드

| 모드 | 동작 |
|------|------|
| `default` | 도구 첫 사용 시마다 권한 요청 |
| `acceptEdits` | 세션 동안 파일 편집 자동 승인 |
| `plan` | 분석/계획만, 수정·실행 불가 (탐색·계획 단계에 최적) |
| `bypassPermissions` | 모든 요청 건너뜀 (안전한 환경에서만) |

## ⚙️ settings.json 권한 (요지)

```json
{
  "permissions": {
    "allow": ["Bash(npm run *)", "Read(./src/**)", "Write(./src/**)"],
    "ask":   ["Bash(git push:*)"],
    "deny":  ["Bash(rm:*)", "Read(./.env*)", "Read(./secrets/**)"]
  }
}
```
- 우선순위: **deny > allow > ask > (없음=물어봄)**
- 패턴: `*`(단일 레벨), `**`(다중 레벨), `:*`(명령 인수)
- 민감 파일(`.env`, `secrets/`)은 항상 `deny`.

## 📂 핵심 파일 위치

| 경로 | 용도 |
|------|------|
| `./CLAUDE.md` | 프로젝트 메모리 (팀 공유, Git) |
| `~/.claude/CLAUDE.md` | 사용자 전역 메모리 (본인만) |
| `.claude/settings.json` | 프로젝트 설정 (권한 등) |
| `.claude/settings.local.json` | 개인 설정 (Git 미커밋) |
| `.claude/commands/` | 커스텀 슬래시 커맨드 |
| `~/.claude/output-styles/` | 사용자 출력 스타일 |
| `.mcp.json` | MCP 서버 설정 |

## 🔌 자주 쓰는 MCP 설치

```bash
# Context7 (최신 라이브러리 문서)
claude mcp add --transport http context7 https://mcp.context7.com/mcp --scope project
# Playwright (브라우저 자동화·스크린샷)
claude mcp add playwright npx @playwright/mcp@latest --scope project
# Sequential thinking
claude mcp add sequential-thinking --scope project -- npx -y @modelcontextprotocol/server-sequential-thinking
```

## 🔄 만능 워크플로우

```
탐색(Explore) → 계획(Plan, think) → 코딩(Code, 검증하며) → 커밋(Commit)
```
UI 작업: **코드 → 스크린샷 → 비교 → 수정** 반복 (1차 70점 → 3차 95점)

## 🧰 설치 빠른 참고

```bash
# macOS PATH 경고 해결
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc && source ~/.zshrc
claude --version

# Windows 설치
irm https://claude.ai/install.ps1 | iex
# Windows npm 실행 정책 오류 시
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---
[← 목차로](../README.md) · *버전·명령어가 다르면 공식문서를 우선하세요.*
