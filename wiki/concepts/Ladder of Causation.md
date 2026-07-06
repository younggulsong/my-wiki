---
type: concept
title: Ladder of Causation
aliases: [인과의 사다리, Pearl의 인과 계층, causal hierarchy, 인과 계층]
domain: [ai, statistics]
tags: [인과관계, Pearl, 인과 추론, Rung]
origin: commissioned
created: 2026-06-29
updated: 2026-06-30
builds_on: ["[[Structural Causal Model]]"]
relates_to: ["[[Causal Inference]]", "[[Counterfactual Reasoning]]", "[[Causal Effect Estimation]]", "[[Causal Discovery]]", "[[LLM for Causal Inference]]", "[[Potential Outcomes Framework]]"]
sources: ["[[(2025) Causal Inference with Large Language Model — A Survey]]"]
---
# Ladder of Causation

> Judea Pearl이 정의한 인과 추론의 세 계층 위계로, 인과 관계에 대한 지식의 강도와 다룰 수 있는 질문의 깊이에 따라 연관(Association), 개입(Intervention), 반사실(Counterfactuals)의 세 단계(Rung)로 구분한 프레임워크.

인과의 사다리는 정보의 성격과 인과적 질문의 성격에 따라 우리가 도달할 수 있는 지식의 층위를 규정한다. 상위 단계(Rung)의 인과 추론을 수행하기 위해서는 하위 단계의 관찰 정보만으로는 부족하며, 시스템의 기저 작동 원리를 담은 더 강한 형태의 인과적 가정이 주어져야 한다.

**Rung 1 — 연관 (Association)**
사다리의 첫 번째 칸은 수동적 관찰(observational)을 통해 획득한 데이터에서 정적인 상관성이나 패턴을 탐색하는 단계다. "열이 나는 사람이 해열제를 복용한 경우 완치율이 높은가?" 혹은 "특정 상품을 구매한 고객이 다른 상품도 구매할 것인가?"와 같이, 변수 간의 조건부 확률 $P(y|x)$를 추정하는 질문들이 여기에 속한다. 고전적인 통계학과 딥러닝을 비롯한 대부분의 현대 지도학습 머신러닝 모델들이 이 Rung 1 단계에 머물러 있으며, 데이터의 겉보기 분포에 의존하여 예측값을 도출한다.

**Rung 2 — 개입 (Intervention)**
두 번째 칸은 외부에서 적극적으로 제어하거나 행동을 취해 시스템의 상태를 변화시킬 때 벌어질 사건을 예측하는 능동적 개입(active intervention)의 단계다. "모든 환자에게 해열제를 강제로 복용하게 만든다면 완치율은 어떻게 달라질 것인가?" 같은 질문을 다루며, 단순 조건부 확률 $P(y|x)$가 아닌, do-연산자를 활용한 분포 $P(y|do(x))$로 형식화된다. 이 단계의 질문에 정확히 답하기 위해서는 단순 관찰 데이터를 넘어 무작위 대조 실험(RCT)을 수행하거나, [[Structural Causal Model]]의 백도어 기준 등을 적용해 [[Confounder]](교란요인)를 제거해야 한다. [[Potential Outcomes Framework]] 역시 처치 효과(treatment effect)를 정의할 때 이 Rung 2의 개입을 기본 전제로 삼는다.

**Rung 3 — 반사실 (Counterfactual)**
사다리의 가장 높은 칸은 이미 과거에 실제로 발생한 사건을 되짚어보며, "만약 실제와 다르게 행동했더라면 결과는 어떻게 되었을까?"라는 가정의 상황을 상상하는 회고적 반사실(retrospective) 분석의 단계다. "철수가 어제 해열제를 먹고 완치되었는데, 만약 어제 해열제를 먹지 않았더라도 완치되었을까?"와 같은 질문이 대표적이다. 이는 집단 수준의 평균적 통계를 넘어 개인 단위의 구체적인 메커니즘을 알아야만 답할 수 있는 질문으로, 확률 표기로는 $P(y_{x'} | x, y)$ 형태로 표현된다. 이 단계에 도달하려면 각 개인의 외생 노이즈를 포함하는 완전한 형태의 [[Structural Causal Model]]과 반사실적 수학 구조가 필요하다.

현대 인공지능 연구에서 LLM을 인과 추론에 결합하는 [[LLM for Causal Inference]] 분야는 이 세 사다리 단계를 모두 평정하는 것을 최종 목표로 삼는다. 텍스트 데이터의 풍부한 시맨틱 관계 덕분에 LLM은 사다리의 첫 칸을 넘나들며 인과 상식을 드러내기도 하지만, 엄밀한 논리가 필요한 Rung 2(개입)와 Rung 3(반사실)의 수학적 연산으로 갈수록 명확한 신뢰성 한계를 드러내기에, 이를 보완하는 기하학적 그래프 및 정량적 구조식과의 결합 연구가 활발히 진행 중이다.

## 관계
- [[Structural Causal Model]]은 사다리의 모든 단계를 수학적으로 기술할 수 있는 표기법(do-calculus 및 반사실 구조식)을 완비한 프레임워크다.
- [[Potential Outcomes Framework]]는 주로 개입(Rung 2)에 의한 처치 효과 추정과 이를 통한 반사실적 정의(Rung 3)의 통계적 식별에 초점을 둔다.
- [[Causal Effect Estimation]]은 주로 개입(Rung 2) 효과의 정량적 평가를 주요 목표로 삼는다.
- [[Counterfactual Reasoning]]은 인과의 사다리에서 가장 난이도가 높은 Rung 3(반사실)에 완벽히 대응하는 추론 기법이다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
