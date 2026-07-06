---
type: concept
title: Slash Command
aliases: [슬래시 명령어, 슬래시 커맨드, / 명령어]
domain: [ai]
tags: [CLI, 인터페이스, Claude Code]
origin: commissioned
created: 2026-07-04
updated: 2026-07-04
builds_on: []
relates_to: ["[[Claude Code]]", "[[Agent Skill]]", "[[Claude Code Command Reference]]"]
sources: []
---
# Slash Command

> 사용자가 `/`로 시작하는 짧은 토큰을 입력해 미리 정의된 동작을 즉시 실행시키는 대화형 인터페이스 패턴.

슬래시 명령어는 자연어 프롬프트보다 빠르고 예측 가능하게 반복 작업을 트리거하기 위한 관례로, Discord·Slack 같은 채팅 봇에서 먼저 대중화됐고 [[Claude Code]]에서는 에이전트 세션을 제어하는 핵심 인터페이스가 됐다. Claude Code는 두 층의 슬래시 명령어를 제공한다. 하나는 `/model`, `/compact`, `/permissions`, `/init`, `/cost`, `/rewind`처럼 하네스에 내장된 명령어로, 세션 설정이나 컨텍스트 관리 같은 프로그램적 동작을 수행한다. 다른 하나는 사용자가 직접 정의하는 커스텀 명령어로, 프로젝트 범위는 `.claude/commands/`에, 개인 범위는 `~/.claude/commands/`에 마크다운 파일로 저장한다. 파일명이 곧 명령어 이름이 되고(`refactor.md` → `/refactor`), 파일 본문이 Claude에게 주입될 지시문이다.

커스텀 명령어 파일은 YAML 프런트매터로 `description`(트리거 설명), `argument-hint`(인자 힌트), `allowed-tools`(허용 도구), `model`(모델 오버라이드)을 지정할 수 있다. 본문에서는 `$ARGUMENTS`로 명령어 뒤에 오는 전체 텍스트를, `$1`·`$2`로 위치 인자를 참조하며, `` !`셸 명령` `` 구문은 실행 결과를 그 자리에 삽입하고 `@경로` 구문은 파일 내용을 인라인한다. 하위 디렉터리로 네임스페이스를 나눌 수 있다(`.claude/commands/frontend/component.md` → `/component`).

슬래시 명령어와 [[Agent Skill]]의 핵심 차이는 호출 방식이다. 슬래시 명령어는 사용자가 명시적으로 `/`를 입력해야 실행되는 반면, 스킬은 과제 설명이 `description`과 일치하면 Claude가 스스로 판단해 자율적으로 호출할 수 있고, 번들 자원을 필요할 때만 불러오는 계층적 로딩을 지원한다.

## 관계
- [[Claude Code]]의 핵심 제어 인터페이스 중 하나다.
- [[Agent Skill]]과 저장 위치·마크다운 형식은 비슷하지만 호출 방식(명시적 대 자율적)이 다르다.
- 실제로 자주 쓰는 내장 명령어와 사용법은 [[Claude Code Command Reference]]에 범주별로 정리했다.

## 출처
- Anthropic Claude Code Commands 문서 (code.claude.com/docs/en/commands, 2026-07 기준).
