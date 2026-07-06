---
type: concept
title: Agent Skill
aliases: [Claude Skill, 에이전트 스킬, SKILL.md]
domain: [ai]
tags: [Claude Code, 컨텍스트 관리, 도구]
origin: commissioned
created: 2026-07-04
updated: 2026-07-04
builds_on: ["[[Claude Code]]"]
relates_to: ["[[Tool Use]]", "[[Context Engineering]]", "[[Slash Command]]"]
sources: []
---
# Agent Skill

> 특정 과제에 필요한 절차·지식·번들 자원을 폴더 단위로 패키징해, 필요할 때만 컨텍스트에 불러오는 Claude Code의 확장 단위.

Agent Skill은 `SKILL.md`라는 마크다운 파일을 중심으로 구성된 폴더(`scripts/`, `references/`, `assets/` 등 보조 디렉터리 포함)로, [[Context Engineering]]의 핵심 문제 — "모든 지식을 컨텍스트 윈도우에 상시 올려두면 비용과 주의 분산이 커진다" — 를 계층적 로딩(progressive disclosure)으로 해결한다. 로딩은 3단계로 이뤄진다. ① 세션 시작 시 모든 스킬의 `name`·`description`(프런트매터)만 컨텍스트에 상주하며, 이것이 Claude가 "지금 이 스킬이 필요한가"를 판단하는 유일한 신호다. ② 과제 설명이 `description`과 맞아떨어지면 `SKILL.md` 본문 전체가 그때 처음 로드된다. ③ 본문이 `@references/api-guide.md`처럼 보조 파일을 명시적으로 지시할 때만 그 파일이 추가로 로드된다 — 자동으로 미리 읽히지 않는다.

이 구조 덕분에 아무리 긴 참고 문서를 스킬에 묶어둬도 실제로 쓰이기 전까지는 토큰 비용이 거의 들지 않는다. 반면 `description`을 모호하게 쓰면("코드 개선" 등) Claude가 언제 스킬을 호출해야 할지 판단하기 어려워지므로, 트리거 조건("무엇을 언제")을 구체적으로 서술하는 것이 자율 호출 성공률을 좌우한다. 스킬은 개인 범위(`~/.claude/skills/`), 프로젝트 범위(`.claude/skills/`, 저장소에 커밋해 팀과 공유), 플러그인 범위로 나뉘어 저장되며, [[Slash Command]]처럼 `/스킬이름`으로 명시적 호출도 가능하다 — 다만 스킬의 본질적 가치는 사용자가 트리거를 몰라도 Claude가 알아서 불러온다는 자율성에 있다.

## 관계
- [[Claude Code]]의 확장 메커니즘 중 컨텍스트 효율을 가장 적극적으로 활용하는 방식이다.
- [[Context Engineering]]의 계층적 로딩 원칙을 구체적으로 구현한 사례다.
- [[Tool Use]]로 스크립트·MCP 도구를 스킬 안에서 실행할 수 있다.
- [[Slash Command]]와 저장 위치·형식은 유사하지만 자율 호출 여부에서 갈린다.

## 출처
- Anthropic Claude Code Skills 문서 (code.claude.com/docs/en/skills, 2026-07 기준).
