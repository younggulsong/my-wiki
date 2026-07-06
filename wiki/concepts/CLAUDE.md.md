---
type: concept
title: CLAUDE.md
aliases: [AGENTS.md, 프로젝트 메모리 파일, Claude 메모리]
domain: [ai]
tags: [Claude Code, 컨텍스트 관리, 프로젝트 설정]
origin: commissioned
created: 2026-07-04
updated: 2026-07-04
builds_on: []
relates_to: ["[[Claude Code]]", "[[Context Engineering]]", "[[Agent Skill]]"]
sources: []
---
# CLAUDE.md

> Claude Code가 세션을 시작할 때마다 자동으로 읽어 들이는, 프로젝트·사용자·조직 단위의 영속적 지시문 파일.

CLAUDE.md는 코드가 아니라 "컨텍스트"다 — Claude는 이 파일의 지시를 따르려 하지만 강제 실행되는 설정값은 아니므로, 모호한 문장은 준수율을 떨어뜨린다. 위치는 다섯 계층으로 나뉘고, 이들은 서로 대체가 아니라 이어붙여져(concatenate) 하나의 컨텍스트로 세션 시작 시 주입된다: 조직이 관리하는 정책 파일(OS별 고정 경로, 제외 불가), 사용자 전역 `~/.claude/CLAUDE.md`, 프로젝트 루트 `CLAUDE.md`(팀과 공유), 커밋하지 않는 개인용 `CLAUDE.local.md`, 그리고 하위 디렉터리별 `CLAUDE.md`(해당 폴더의 파일을 건드릴 때만 지연 로드). 더 구체적인 범위의 지시가 상위 정책보다 우선한다.

`@경로` 구문으로 다른 파일을 이 안에 임포트할 수 있다(`@docs/architecture.md`) — 다만 임포트된 파일도 세션 시작 시 그대로 로드되므로, [[Agent Skill]]의 계층적 로딩과 달리 컨텍스트 비용을 줄여주지는 않고 순수히 파일 재사용·정리 목적이다. 첫 임포트 시 Claude Code는 어떤 파일들이 불려오는지 보여주고 사용자 승인을 한 번 요구한다. `/init` 명령어가 저장소를 스캔해 초안 CLAUDE.md를 생성해 주며, 이미 AGENTS.md(여러 에이전트 도구가 공유하는 표준 규약)가 있다면 Claude Code는 이를 직접 읽지 않으므로 `@AGENTS.md` 임포트나 심링크로 단일 진실 소스를 유지해야 한다.

CLAUDE.md와 대비되는 것이 자동 메모리(auto memory)다 — CLAUDE.md는 사람이 쓰는 규칙이고, 자동 메모리는 Claude가 스스로 기록하는 학습된 패턴(빌드 명령, 디버깅 통찰 등)이며 세션마다 앞부분 일부(최대 200줄/25KB)만 불러온다.

## 관계
- [[Claude Code]]가 세션 시작 시 자동으로 로드하는 프로젝트 메모리 메커니즘이다.
- [[Agent Skill]]과 달리 임포트해도 전체가 즉시 로드되어 [[Context Engineering]]의 계층적 로딩 이점을 취하지 못한다.

## 출처
- Anthropic Claude Code Memory 문서 (code.claude.com/docs/en/memory, 2026-07 기준).
