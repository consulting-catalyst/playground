# 13. 훅(Hooks)

> 한 줄 요약: 클로드가 도구를 실행할 때마다 자동으로 내 스크립트가 실행되게 만드는 자동화 기능입니다.

## 🎯 학습 목표
- 훅(Hook)이 무엇이고 왜 쓰는지 이해한다.
- 훅 이벤트의 종류를 이해한다.
- Slack 알림 훅을 예제로 직접 만들 수 있다.
- 클로드가 주는 JSON input을 `jq`로 파싱해 활용할 수 있다.
- `settings.json`에 훅 설정 구조를 작성할 수 있다.

---

## 훅(Hook)이란?

**훅(Hook)** 은 "클로드가 특정 행동을 할 때 자동으로 내 스크립트도 함께 실행"하게 만드는 기능입니다.

생활 속 비유:
> 우체통에 편지가 도착하면 알림이 오는 것처럼, 클로드가 "파일을 수정했다"거나 "작업을 완료했다"는 이벤트가 발생하면 내가 지정한 스크립트를 자동 실행합니다.

예를 들어:
- 클로드가 파일을 저장할 때마다 → **Prettier 자동 실행** (코드 포맷팅)
- 클로드가 작업을 완료할 때 → **Slack 채널에 알림 전송**
- 클로드가 특정 명령을 실행하려 할 때 → **`.env` 파일 접근 차단**
- 클로드가 도구를 사용하기 전 → **로그 기록**

훅은 `/hooks` 명령어로 관리합니다.

---

## 훅 설정 위치

훅은 `settings.json`에 설정합니다. [권한 관리](./05-권한과-안전.md)에서 다룬 것과 같은 파일입니다.

```
.claude/
└── settings.json    ← 프로젝트 훅 (팀과 공유)

~/.claude/
└── settings.json    ← 개인 전역 훅 (내 컴퓨터 전체)
```

---

## 이벤트 종류

클로드 코드가 제공하는 주요 훅 이벤트는 다음과 같습니다.

> 아래 이벤트 이름은 Claude Code 공식 문서 기준의 대표적인 이름입니다. 버전에 따라 달라질 수 있으므로 [공식문서 Hooks 참조](https://docs.claude.com/ko/docs/claude-code/hooks)에서 반드시 확인하세요.

| 이벤트 | 발생 시점 | 주요 활용 |
|--------|-----------|-----------|
| `PreToolUse` | 클로드가 도구를 실행하기 **직전** | 위험한 명령 추가 차단, 로깅 |
| `PostToolUse` | 클로드가 도구를 실행한 **직후** | 포맷터 실행, 결과 기록 |
| `Notification` | 클로드가 알림을 보낼 때 | Slack/이메일 알림 전송 |
| `Stop` | 클로드가 응답을 완료했을 때 | 작업 완료 알림 |

훅 스크립트는 표준 입력(stdin)으로 **JSON 형태의 이벤트 정보**를 받습니다. 이 JSON을 파싱하면 어떤 도구가 실행됐는지, 어떤 파일이 수정됐는지 등을 알 수 있습니다.

---

## settings.json 훅 설정 구조

기본 구조는 다음과 같습니다.

```json
{
  "hooks": {
    "이벤트이름": [
      {
        "matcher": "매칭 조건 (선택사항)",
        "hooks": [
          {
            "type": "command",
            "command": "실행할 쉘 명령어"
          }
        ]
      }
    ]
  }
}
```

> `matcher`를 쓰면 특정 도구나 파일 패턴에만 훅이 반응하도록 좁힐 수 있습니다. 비워두면 해당 이벤트가 발생할 때마다 항상 실행됩니다.

---

## 예제 1: Slack 알림 추가하기

클로드가 작업을 완료할 때마다 Slack 채널에 알림을 보내는 훅입니다.

### 준비물: Slack Webhook URL

Slack 워크스페이스에서 **Incoming Webhook**을 설정해 URL을 발급받아야 합니다.  
Slack 공식 안내: [Slack 공식문서](https://slack.com/intl/ko-kr)에서 "Incoming Webhooks" 검색

### 훅 스크립트 작성

`.claude/hooks/notify-slack.sh`:

```bash
#!/bin/bash
# 클로드 작업 완료 시 Slack 알림 전송

WEBHOOK_URL="https://hooks.slack.com/services/여기에/슬랙/웹훅URL"
MESSAGE="클로드 코드가 작업을 완료했습니다."

curl -s -X POST \
  -H 'Content-type: application/json' \
  --data "{\"text\": \"$MESSAGE\"}" \
  "$WEBHOOK_URL"
```

스크립트에 실행 권한 부여 (macOS/Linux):

```bash
chmod +x .claude/hooks/notify-slack.sh
```

### settings.json 설정

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": ".claude/hooks/notify-slack.sh"
          }
        ]
      }
    ]
  }
}
```

이제 클로드가 응답을 마칠 때마다 Slack 메시지가 전송됩니다.

> **Windows 사용자:** `.sh` 대신 `.bat` 또는 PowerShell 스크립트(`.ps1`)를 사용하고, `curl`이 없다면 `Invoke-RestMethod`를 사용하세요.

---

## 예제 2: 클로드 input(JSON)을 jq로 파싱해 활용하기

훅 스크립트는 실행될 때 클로드로부터 **JSON 데이터를 표준 입력(stdin)** 으로 받습니다. 이 데이터에는 어떤 이벤트가 발생했는지, 어떤 도구가 실행됐는지, 어떤 파일이 관련됐는지 등의 정보가 담겨 있습니다.

이 JSON을 처리하려면 **`jq`** 라는 도구가 필요합니다.

### jq란?

**jq**는 터미널에서 JSON 데이터를 다루는 전용 도구입니다. JSON에서 특정 값을 꺼내거나 필터링할 수 있습니다.

```bash
# 예: JSON에서 "tool_name" 필드만 꺼내기
echo '{"tool_name": "Write", "path": "/src/app.js"}' | jq '.tool_name'
# 출력: "Write"
```

### jq 설치 방법

**macOS** — [Homebrew](https://brew.sh/) 필요:
```bash
brew install jq
```

**Windows** — [Chocolatey](https://chocolatey.org/) 사용:
```powershell
choco install jq
```

Windows에서 Chocolatey가 없다면 [jq 공식 다운로드 페이지](https://jqlang.org/download/)에서 직접 설치할 수 있습니다.

> Homebrew는 macOS용 패키지 관리 도구입니다. 터미널에서 `brew install 패키지명` 한 줄로 도구를 설치할 수 있습니다.  
> Chocolatey는 Windows용 패키지 관리 도구로, 역할이 동일합니다.

### JSON input 파싱 훅 예제

파일이 수정될 때마다 어떤 파일이 수정됐는지 로그로 남기는 훅입니다.

`.claude/hooks/log-file-changes.sh`:

```bash
#!/bin/bash
# 클로드가 파일을 수정할 때마다 로그 기록

# 표준 입력에서 JSON 읽기
INPUT=$(cat)

# jq로 필요한 값 추출 (공식문서 확인 권장: 필드명이 버전마다 다를 수 있음)
TOOL_NAME=$(echo "$INPUT" | jq -r '.tool_name // "unknown"')
FILE_PATH=$(echo "$INPUT" | jq -r '.tool_input.path // "unknown"')
TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')

# 로그 파일에 기록
echo "[$TIMESTAMP] 도구: $TOOL_NAME | 파일: $FILE_PATH" >> .claude/hooks/activity.log
```

### settings.json 설정

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "command",
            "command": ".claude/hooks/log-file-changes.sh"
          }
        ]
      }
    ]
  }
}
```

`matcher`에 `"Write|Edit"`를 지정해서 파일 쓰기/편집 도구에만 반응하게 했습니다.

### JSON input 구조 예시

클로드가 훅 스크립트에 넘기는 JSON의 구조는 대략 다음과 같습니다 (공식문서 확인 권장):

```json
{
  "tool_name": "Write",
  "tool_input": {
    "path": "/Users/나/프로젝트/src/app.js",
    "content": "...파일 내용..."
  }
}
```

`jq`로 원하는 필드를 뽑아 조건 분기나 알림 메시지 생성에 활용할 수 있습니다.

---

## 실전 팁: Prettier 자동 실행 훅

파일을 저장할 때마다 코드 포맷터(Prettier)를 자동 실행하는 훅 예시입니다.

`.claude/hooks/prettier.sh`:

```bash
#!/bin/bash
INPUT=$(cat)
FILE_PATH=$(echo "$INPUT" | jq -r '.tool_input.path // ""')

# .js, .ts, .jsx, .tsx 파일에만 실행
if echo "$FILE_PATH" | grep -qE '\.(js|ts|jsx|tsx)$'; then
  npx prettier --write "$FILE_PATH" 2>/dev/null
fi
```

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write",
        "hooks": [
          {
            "type": "command",
            "command": ".claude/hooks/prettier.sh"
          }
        ]
      }
    ]
  }
}
```

이 훅이 있으면 클로드가 JS/TS 파일을 저장할 때마다 자동으로 코드 스타일이 정리됩니다.

---

## `/hooks` 명령어로 훅 관리

클로드 코드 내에서 `/hooks`를 입력하면 현재 설정된 훅 목록을 확인하고 관리할 수 있습니다.

```
/hooks
```

훅이 제대로 등록됐는지 확인하거나, 일시적으로 훅을 비활성화할 때 사용합니다.

---

## ⚠️ 자주 하는 실수

- **스크립트 실행 권한 없음 (macOS/Linux)**: `.sh` 파일을 만들면 `chmod +x 파일명.sh`로 실행 권한을 줘야 합니다. 없으면 "Permission denied" 오류가 납니다.
- **Windows에서 .sh 스크립트 실행 안 됨**: Windows는 `.sh` 대신 `.bat` 또는 PowerShell 스크립트를 사용해야 합니다. `command`에 `powershell -File .claude/hooks/script.ps1` 형식으로 지정하세요.
- **jq 미설치**: `jq: command not found` 오류가 나면 위의 설치 방법을 따르세요.
- **JSON 필드명 오류**: 훅에서 받는 JSON 필드명은 Claude Code 버전마다 다를 수 있습니다. 실제 input을 먼저 파일에 기록해보고 구조를 확인한 뒤 파싱하세요.
  ```bash
  # 디버깅용: input 전체를 파일에 저장
  cat >> /tmp/claude-hook-debug.log
  ```
- **Webhook URL 노출**: Slack Webhook URL은 민감 정보입니다. `settings.json`에 직접 쓰지 말고, 환경 변수나 별도 파일(`.gitignore`에 추가)에 관리하세요.

---

## ✅ 체크리스트
- [ ] 훅이 "이벤트 발생 시 자동 실행 스크립트"라는 개념을 이해했다.
- [ ] `settings.json`의 `"hooks"` 섹션에 훅 설정을 추가했다.
- [ ] 스크립트에 실행 권한을 부여했다 (macOS/Linux: `chmod +x`).
- [ ] `jq`를 설치하고 `echo '{"key":"value"}' | jq '.key'`를 실행해봤다.
- [ ] `/hooks` 명령어로 등록된 훅을 확인했다.

## 📚 참고 링크
- [[공식 문서] Claude Code 훅 시작하기](https://docs.claude.com/ko/docs/claude-code/hooks-guide)
- [[공식 문서] Hooks 참조](https://docs.claude.com/ko/docs/claude-code/hooks)
- [슬랙(Slack) 공식문서](https://slack.com/intl/ko-kr)
- [슬랙(Slack) 다운로드 (데스크탑)](https://slack.com/intl/ko-kr/downloads/)
- [jq 공식문서 다운로드](https://jqlang.org/download/)
- [Homebrew (macOS 패키지 관리자)](https://brew.sh/)
- [Chocolatey (Windows 패키지 관리자)](https://chocolatey.org/)

## ➡️ 다음 챕터
- [14. 스킬과 플러그인](./14-스킬과-플러그인.md) — 커스텀 커맨드에서 한 발 더 나아가, 미리 작성한 스크립트를 직접 실행하는 스킬과 마켓플레이스를 다룹니다.
