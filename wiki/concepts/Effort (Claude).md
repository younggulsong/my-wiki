---
type: concept
title: Effort (Claude)
aliases: [effort 파라미터, 추론 강도, xhigh]
domain: [ai]
tags: [Claude, Anthropic, 추론, 파라미터]
origin: commissioned
created: 2026-07-04
updated: 2026-07-04
builds_on: ["[[Claude]]"]
relates_to: ["[[Large Reasoning Model]]", "[[Claude Code]]", "[[Claude Pricing]]"]
sources: []
---
# Effort (Claude)

> Claude가 응답 하나에 쓸 사고·행동의 깊이를 low~max 다섯 단계로 조절하는 API/제품 파라미터로, 과거의 고정 토큰 예산(`budget_tokens`) 방식을 대체했다.

초기 확장 사고(extended thinking)는 `budget_tokens`로 사고에 쓸 토큰 수를 직접 지정하는 방식이었지만, 이는 과제 난이도와 무관한 고정값이라 비효율적이었다. 최신 Claude 계열(Opus 4.6 이후, Sonnet 4.6 이후)은 이를 어댑티브 사고(`thinking: {type: "adaptive"}`)로 대체했다 — 모델이 스스로 "이 문제에 얼마나 생각해야 하는가"를 판단한다. `effort` 파라미터는 이 판단의 상한과 전반적인 산출 소비량을 `low`·`medium`·`high`·`xhigh`·`max` 다섯 단계로 조절하는 별도 레버다: 낮은 effort는 도구 호출을 더 통합하고 서두를 줄여 토큰을 아끼고, 높은 effort는 철저한 검증과 탐색을 대가로 더 많은 토큰을 쓴다. Claude Code에서는 `xhigh`가 대부분의 코딩·에이전틱 작업에 권장되는 기본값으로 쓰인다.

모델 선택과 effort 조정은 상호 보완적인 두 지렛대다 — Opus는 Sonnet보다 깊은 추론에 강하지만 입출력 토큰당 비용이 약 40% 높고, Haiku는 변수명 변경이나 정형화된 반복 작업처럼 지능이 크게 필요 없는 과제에 가장 저렴하다. 실전에서는 같은 모델 안에서 effort만 낮추는 것이 모델을 통째로 바꾸는 것보다 비용 대비 품질 손실이 적은 경우가 많으며, Claude Code의 `/model opusplan` 같은 하이브리드 모드는 설계·계획 단계에는 Opus를, 실제 코드 생성 단계에는 Sonnet을 자동으로 번갈아 쓰게 한다.

## 관계
- [[Claude]] 모델 계열 전반에 적용되는 추론 깊이 제어 메커니즘이다.
- [[Large Reasoning Model]]이 추론을 모델 학습 단계에서 내재화한다면, effort는 추론 단계(inference-time)에서 그 깊이를 조절한다.
- [[Claude Code]]의 모델 선택 전략과 [[Claude Pricing]]의 비용 구조에 직접 영향을 준다.

## 출처
- Anthropic claude-api 스킬 참조 문서 및 Model Migration Guide, 2026-07 기준.
