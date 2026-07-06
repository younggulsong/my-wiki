---
type: concept
title: Claude Pricing
aliases: [Claude 요금제, Claude 구독 플랜, Claude Max, Claude Pro, Claude Team]
domain: [ai]
tags: [Anthropic, 요금제, Claude Code]
origin: commissioned
created: 2026-07-04
updated: 2026-07-04
builds_on: []
relates_to: ["[[Claude]]", "[[Claude Code]]"]
sources: []
---
# Claude Pricing

> Claude.ai와 Claude Code의 사용량·모델 접근 권한을 등급별로 나누는 Anthropic의 구독 상품 체계(Free/Pro/Max/Team/Enterprise).

요금제는 두 축으로 Claude Code 사용성을 결정한다 — 어떤 모델([[Claude]] 계열)에 접근 가능한지, 그리고 5시간 세션·주간 단위로 얼마나 많은 프롬프트·시간을 쓸 수 있는지다. Free 요금제는 웹·앱 채팅만 제공하고 Claude Code 자체를 포함하지 않는다. Pro($20/월)부터 Claude Code가 열리며 Sonnet·Opus 계열에 접근할 수 있고, 5시간 세션당 약 45회 프롬프트, 주간으로는 대략 40~80 Sonnet-시간이 배정된다. Max 요금제는 Pro 대비 5배(Max 5x, $100/월) 또는 20배(Max 20x, $200/월) 사용량 배수를 제공하며, 바쁜 시간대 우선 처리 등 추가 혜택이 딸려온다. Team 요금제는 좌석당 가격이 이원화돼 있는데, Claude Code는 표준 좌석(Standard, $20)이 아니라 프리미엄 좌석(Premium, $100, 최소 5석)에만 포함된다는 점이 자주 놓치는 함정이다. Enterprise는 사용량 기반 커스텀 계약으로, 고정 한도 없이 소비한 만큼 과금되고 500K 컨텍스트 윈도우 등 확장 옵션을 지원한다.

API를 통한 종량제(pay-as-you-go) 접근은 별도로, 토큰당 과금되며 Claude Code 자체는 포함하지 않는다 — Claude Code는 어디까지나 구독 요금제의 기능이다. Anthropic은 세션 한도를 주기적으로 조정하는데, 예컨대 2026-05-06에는 Pro/Max/Team 전 등급의 5시간 한도를 두 배로 늘리고 이전에 있던 '피크 시간대 한도 축소'를 폐지해 시간대와 무관하게 동일 한도를 적용하도록 바꿨다. 이런 수치는 발표 시점마다 바뀌므로, 이 노트의 구체적 액수보다 "요금제 등급이 모델 접근권과 사용량 한도를 함께 결정한다"는 구조 자체를 기억하는 편이 오래간다.

## 관계
- [[Claude]] 모델 계열 중 어느 것을 쓸 수 있는지를 요금제 등급이 게이트한다.
- [[Claude Code]]는 Pro 이상 요금제에서만 활성화되며, Team은 프리미엄 좌석에서만 제공된다.

## 출처
- Anthropic Claude Pricing 페이지(claude.com/pricing) 및 지원 문서, 2026-07 기준(수치는 변동 가능).
