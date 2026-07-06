---
type: concept
title: Auto-Compact (Claude Code)
aliases: [/compact, 자동 압축, 컨텍스트 압축]
domain: [ai]
tags: [Claude Code, 컨텍스트 관리, 압축]
origin: commissioned
created: 2026-07-04
updated: 2026-07-04
builds_on: ["[[Claude Code]]", "[[CLAUDE.md]]"]
relates_to: ["[[Context Engineering]]"]
sources: []
---
# Auto-Compact (Claude Code)

> 컨텍스트 윈도우가 한계에 근접하면 Claude Code가 대화 이력을 자동으로 요약해 압축하되, 프로젝트 규칙 파일([[CLAUDE.md]])만은 디스크에서 다시 읽어 그대로 재주입하는 세션 관리 메커니즘.

자동 압축은 CLI에서는 컨텍스트 사용량이 한계의 약 95%, VS Code 확장에서는 압축 과정 자체가 쓸 여유분(약 20%)을 남겨두려 약 75%에 도달하면 트리거된다(끄는 옵션은 없고, `/compact`로 언제든 수동 실행도 가능하다). 압축이 일어나면 그동안의 대화 턴·도구 실행 결과 대부분은 AI가 생성한 요약 메시지로 대체되지만, 프로젝트 루트의 CLAUDE.md와 자동 메모리(앞부분 200줄/25KB)는 요약되는 대신 **디스크에서 다시 읽혀 그대로 재주입**된다. 반면 하위 디렉터리별 CLAUDE.md는 이 재주입에서 제외되고, Claude가 나중에 그 디렉터리의 파일을 다시 읽을 때에만 재로드된다.

이 비대칭 때문에 "압축 후에도 절대 잊으면 안 되는 규칙"은 CLAUDE.md 안에 `## Compact Instructions` 같은 별도 섹션으로 명시해 두는 것이 실전 요령이다 — 이 섹션은 압축이 수동이든 자동이든 매번 그대로 재주입되므로, 아키텍처 결정이나 git 워크플로처럼 요약 과정에서 뭉개지기 쉬운 세부사항을 지켜준다. `/context` 명령으로 압축 전에 현재 컨텍스트가 무엇으로 채워져 있는지(파일 읽기, 도구 출력, 대화 등) 미리 확인할 수 있다. 이는 Claude API 자체의 압축(compaction) 베타 기능과는 다른 층위의 메커니즘이다 — API 압축은 저수준 프로토콜 기능이고, Claude Code의 `/compact`는 그 위에 CLAUDE.md 보존 로직을 얹은 사용자 대상 상위 기능이다.

## 관계
- [[Claude Code]]가 긴 세션에서도 컨텍스트 윈도우를 넘기지 않도록 하는 핵심 메커니즘이다.
- [[CLAUDE.md]]는 압축 대상에서 예외 처리되어 디스크에서 재주입되며, 하위 디렉터리 CLAUDE.md는 예외다.
- [[Context Engineering]]이 강조하는 "필요한 것만 컨텍스트에 남긴다"는 원칙을 세션 수명 전체에 적용한 사례다.

## 출처
- Anthropic Claude Code Memory 문서 (code.claude.com/docs/en/memory, 2026-07 기준).
