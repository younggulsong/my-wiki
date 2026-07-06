---
type: concept
title: Permission Mode (Claude Code)
aliases: [권한 모드, acceptEdits, bypassPermissions, dangerously skip permissions]
domain: [ai]
tags: [Claude Code, 보안, 권한]
origin: commissioned
created: 2026-07-04
updated: 2026-07-04
builds_on: ["[[Claude Code]]"]
relates_to: ["[[Hook (Claude Code)]]", "[[Human-in-the-Loop]]"]
sources: []
---
# Permission Mode (Claude Code)

> Claude Code가 도구 호출 전에 사용자 승인을 요구할지, 자동으로 진행할지를 결정하는 게이트 시스템으로, 모드(mode)와 세부 규칙(rule) 두 층으로 구성된다.

가장 바깥 층은 모드다. 기본값 `default`는 각 도구를 처음 쓸 때마다 승인을 묻고 "다시 묻지 않기"를 선택하면 그 규칙이 저장된다. `acceptEdits`는 파일 편집·`mkdir`·`mv`·`cp` 같은 되돌리기 쉬운 작업을 작업 디렉터리 안에서 자동 승인한다. `plan`은 읽기 전용 명령과 파일 읽기만 허용해 아직 아무것도 바꾸지 않고 탐색·분석만 하게 강제한다. `bypassPermissions`("권한 확인 건너뛰기")는 명시적 `ask` 규칙과 `rm -rf /`류 회로 차단기를 뺀 거의 모든 승인을 생략하므로, 격리된 VM·컨테이너 밖에서 쓰면 위험하다.

모드 안쪽에는 규칙 층이 있다. `permissions.allow`/`deny`/`ask` 배열에 `도구이름` 또는 `도구이름(세부지정)` 형태의 규칙을 적는다 — 예를 들어 `Bash(npm run *)`는 `npm run`으로 시작하는 명령만, `Read(~/.ssh/**)`는 특정 경로 패턴을, `mcp__github__*`는 GitHub MCP 서버의 모든 도구를 가리킨다. 이 규칙들은 조직 관리 정책(managed) → CLI 플래그 → 로컬 프로젝트 설정 → 공유 프로젝트 설정 → 사용자 설정 순으로 평가되며, **어느 계층에서든 하나의 `deny`가 걸리면 다른 계층의 `allow`가 있어도 차단이 이긴다** — 즉 안전 쪽으로 편향된 병합 규칙이다.

권한 시스템과 [[Hook (Claude Code)]]의 차이는 성격에 있다. 권한은 "허용/거부/질문"이라는 세 값으로만 답하는 선언적 게이트인 반면, 훅은 임의의 스크립트를 돌려 URL 패턴 검사처럼 문자열 매칭만으로는 놓치기 쉬운 경우(옵션 순서, 변수 치환 등으로 우회되는 `Bash(curl http://*)` 같은 규칙)를 프로그래밍적으로 보강한다.

## 관계
- [[Claude Code]]의 안전장치로, 파괴적이거나 되돌리기 어려운 행동 앞에서 [[Human-in-the-Loop]] 확인을 강제한다.
- [[Hook (Claude Code)]]과 함께 동작하지만, 훅은 프로그래밍 가능한 보강 레이어이고 권한은 선언적 규칙 레이어라는 점에서 다르다.

## 출처
- Anthropic Claude Code Permissions 문서 (code.claude.com/docs/en/permissions, 2026-07 기준).
