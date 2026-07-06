---
type: concept
title: Causal Inference
aliases: [인과 추론, 인과 분석, 인과관계 추론]
domain: [ai, statistics]
tags: [인과관계, Pearl, 통계, Rubin]
origin: commissioned
created: 2026-06-29
updated: 2026-06-30
builds_on: ["[[Structural Causal Model]]", "[[Potential Outcomes Framework]]", "[[Ladder of Causation]]"]
relates_to: ["[[Causal Discovery]]", "[[Causal Effect Estimation]]", "[[Counterfactual Reasoning]]", "[[LLM for Causal Inference]]", "[[Confounder]]", "[[Collider]]", "[[Mediator]]"]
sources: ["[[(2025) Causal Inference with Large Language Model — A Survey]]"]
---
# Causal Inference

> 관찰된 데이터 뒤에 있는 인과 메커니즘을 규명하고, 개입(intervention)이나 반사실적 시나리오 하에서 발생할 결과를 수학적·통계적으로 예측하는 분야.

인과 추론은 단순히 변수들 간의 연관성이나 상관관계(correlation)를 파악하는 것을 넘어, "A라는 조치가 실제로 B라는 결과를 야기했는가?"라는 인과적 질문에 답하고자 하는 학문이다. 데이터 사이언스와 머신러닝의 예측 모델은 대개 관찰 데이터를 바탕으로 패턴을 인식하는 데 집중하지만, 이러한 연관성 기반의 예측은 행동의 변화나 정책적 개입이 수반되었을 때 작동하지 않는 경우가 많다. 예를 들어, 기온이 높아지면 아이스크림 판매량과 익사 사고율이 동시에 증가하여 두 변수 사이에 높은 상관관계가 관찰되지만, 아이스크림 판매를 금지한다고 해서 익사 사고가 줄어들지는 않는다. 인과 추론은 이러한 외견상의 연관성 속에서 공통의 원인인 [[Confounder]](교란요인)를 통제하고 진짜 원인과 결과의 연결 고리를 추출해 내는 작업을 수행한다.

현대 인과 추론은 크게 두 가지의 학문적 패러다임을 중심으로 발전해 왔다. 첫째는 도널드 루빈(Donald Rubin)이 정립한 [[Potential Outcomes Framework]](잠재 결과 프레임워크 또는 Rubin Causal Model)로, 개별 개체가 특정 조치를 받았을 때와 받지 않았을 때 얻을 수 있는 잠재적 결과들의 차이를 비교하여 인과 효과를 추정한다. 둘째는 주디아 펄(Judea Pearl)이 제안한 [[Structural Causal Model]](SCM, 구조적 인과 모델)로, 시스템 내 변수들 간의 인과적 종속 관계를 방향 비순환 그래프(DAG)와 구조 방정식으로 명시하고 d-separation, do-calculus 같은 그래프 이론적 도구를 사용하여 인과 효과를 식별한다. 두 프레임워크는 서로 다른 수학적 표기법과 철학을 사용하지만, 개입과 반사실적 상태를 다룬다는 점에서 근본적으로 상호 보완적이며 동등한 인과 논리를 공유한다.

인과 추론의 핵심 당면 과제는 데이터 속의 원인 구조를 이해하는 수준에 따라 세 단계의 위계로 나뉘며, 이를 [[Ladder of Causation]](인과의 사다리)이라고 부른다. 가장 기초적인 단계는 단순히 관찰된 데이터의 통계적 의존성을 다루는 연관(Association)이며, 두 번째 단계는 외부의 개입을 통해 시스템의 상태를 바꿀 때의 반응을 예측하는 개입(Intervention), 마지막 단계는 이미 지나간 과거의 사건을 되짚어 가설적 시나리오를 구상하는 반사실(Counterfactual)이다. 또한 연구 방법론의 관점에서 보면 데이터로부터 인과 관계 그래프 자체를 복원하는 [[Causal Discovery]]와, 주어진 그래프 혹은 가정을 토대로 실제 인과 효과의 크기를 추정하는 [[Causal Effect Estimation]]으로 구체적인 연구 방향이 나뉜다. 최근에는 인간의 상식 지식과 고차원 텍스트 이해 능력을 가진 대형 언어 모델(LLM)을 이들 인과 추론 프로세스에 결합하는 [[LLM for Causal Inference]] 연구가 활발히 전개되고 있다.

## 관계
- [[Potential Outcomes Framework]]는 개별 단위의 잠재적 결과 대비를 통해 인과 효과를 정의하는 통계적 패러다임이다.
- [[Structural Causal Model]]은 인과 관계를 DAG와 연립 구조 방정식으로 형식화하여 그래프 기반의 개입 및 반사실 분석을 가능하게 한다.
- [[Ladder of Causation]]은 인과 추론이 다루는 질문의 수준을 연관, 개입, 반사실의 3단계로 정립하여 추론의 복잡도를 정의한다.
- [[Confounder]]는 처치와 결과에 동시에 영향을 미쳐 거짓 연관성을 만들어내므로, 인과 효과 추정 시 반드시 적절하게 통제되거나 보정되어야 한다.
- [[Collider]]와 [[Mediator]]는 인과 경로 상에서 각각 공통의 결과물과 중간 매개체 역할을 하며, 이들을 조건부화할 때 발생하는 효과는 교란요인 통제와는 다른 특성을 지닌다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
