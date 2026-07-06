---
type: concept
title: Agents-A1
aliases: [Agents A1]
domain: [ai]
tags: [에이전트, MoE, LLM]
origin: commissioned
created: 2026-07-05
updated: 2026-07-05
builds_on: ["[[Horizon Scaling]]", "[[Mixture of Experts]]"]
relates_to: []
sources: ["[[(2026) Agents-A1]]"]
---
# Agents-A1

> 상하이 AI 연구소(Shanghai AI Laboratory)의 InternScience 그룹이 개발한, Horizon Scaling 패러다임 기반의 35B Mixture-of-Experts(MoE) 에이전트 모델.

Agents-A1은 단순한 파라미터 스케일링에서 벗어나, 복잡하고 장기적인 의사결정 시퀀스(long-horizon trajectories)를 학습하는 데 초점을 맞춘 오픈소스 에이전트 전용 모델이다. 총 35B의 파라미터를 가지고 있으나 토큰당 활성화되는 파라미터는 3B 수준으로 매우 효율적이며, 256개의 라우팅된 전문가(routed experts) 중 8개를 매 토큰마다 활성화하는 MoE 구조를 지니고 있다.

동작적으로는 최대 256K(262,144 토큰)의 초대형 컨텍스트 윈도우를 기본 지원하며, 긴 컨텍스트에서의 생성 속도 저하를 극복하기 위해 40개의 Transformer 레이어 끝에 1개의 Multi-Token Prediction(MTP) 레이어를 얹어 10~30%의 추론 가속을 얻었다. native function calling 설계로 API, 검색 엔진, 코드 인터프리터 등 다양한 외부 도구 연동 능력이 극대화되어 장기적 태스크에서 조 단위 파라미터 모델들에 견줄 만한 에이전트 성능을 낸다.

## 관계
- [[Horizon Scaling]]을 주요 설계 철학으로 삼아, 파라미터 크기보다 에이전트의 장기적 행동 궤적 학습량에 초점을 맞추었다.
- 아키텍처적으로 `qwen3.5_moe` 모델 구조를 기반으로 확장 및 정렬되었다.

## 출처
- [[(2026) Agents-A1]]
