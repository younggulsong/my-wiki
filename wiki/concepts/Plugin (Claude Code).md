---
type: concept
title: Plugin (Claude Code)
aliases: [Claude Code 플러그인, plugin.json, 마켓플레이스]
domain: [ai]
tags: [Claude Code, 배포, 확장]
origin: commissioned
created: 2026-07-04
updated: 2026-07-04
builds_on: ["[[Claude Code]]"]
relates_to: ["[[Agent Skill]]", "[[Slash Command]]", "[[Hook (Claude Code)]]", "[[Model Context Protocol (MCP)]]"]
sources: []
---
# Plugin (Claude Code)

> 스킬·서브에이전트·훅·MCP 서버를 하나의 배포 단위로 묶어, 프로젝트 간 또는 팀 간에 마켓플레이스를 통해 공유·설치할 수 있게 하는 Claude Code의 패키징 형식.

`.claude/skills/`나 `.claude/agents/`에 직접 파일을 두는 방식은 한 프로젝트 안에서만 유효한 즉석 커스터마이징이다. 플러그인은 이를 프로젝트 경계 밖으로 꺼내 버전을 매기고 배포 가능하게 만든다. 플러그인 루트에는 `.claude-plugin/plugin.json` 매니페스트 하나만 있고 — `name`(필수, `/플러그인이름:스킬이름` 형태로 네임스페이스가 됨), `version`(생략 시 git 커밋 SHA로 대체), `description`, `author` 등을 기술한다 — 실제 구성 요소인 `skills/`, `agents/`, `hooks/hooks.json`, `.mcp.json`, `bin/`(Bash PATH에 추가되는 실행 파일) 등은 매니페스트 폴더가 아니라 플러그인 루트에 나란히 놓인다. 스킬이 하나뿐이면 네임스페이스 없이 `/플러그인이름`으로 바로 호출되는 단축 형태도 허용한다.

배포는 마켓플레이스로 이뤄진다. 마켓플레이스는 `.claude-plugin/marketplace.json`에 플러그인 목록(저장소 URL, 특정 커밋에 고정된 버전 등)을 나열한 GitHub 저장소일 뿐이며, `/plugin marketplace add org/repo`로 등록한 뒤 `/plugin install 플러그인이름`으로 설치한다. Anthropic이 큐레이션하는 공식 마켓플레이스와 커뮤니티 마켓플레이스가 있고, 누구나 자신의 저장소를 사설 마켓플레이스로 등록할 수 있다. 요컨대 플러그인 대 단독 `.claude/` 설정의 선택은 "이 커스터마이징을 다른 프로젝트나 팀원에게 재사용시킬 것인가"에 달려 있다 — 재사용할 계획이 없다면 플러그인화는 불필요한 오버헤드다.

## 관계
- [[Claude Code]]의 확장 메커니즘([[Agent Skill]]·[[Slash Command]]·[[Hook (Claude Code)]]·[[Model Context Protocol (MCP)]])을 하나의 배포 단위로 묶는 상위 패키징 계층이다.

## 출처
- Anthropic Claude Code Plugins 문서 (code.claude.com/docs/en/plugins, code.claude.com/docs/en/plugins-reference, 2026-07 기준).
