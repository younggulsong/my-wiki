---
type: concept
title: Mediator
aliases: [매개요인, 매개변수, Mediating Variable]
domain: [statistics, ai]
tags: [인과관계, 통계]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: []
relates_to: ["[[Confounder]]", "[[Collider]]", "[[Structural Causal Model]]"]
sources: ["[[(2025) Causal Inference with Large Language Model — A Survey]]"]
---
# Mediator

> 처치 변수(Treatment)와 결과 변수(Outcome) 사이의 인과적 경로 중간에 위치하여, 처치의 인과적 효과가 결과로 전달되는 중간 매개 메커니즘을 설명하는 변수.

매개변수는 처치가 결과에 영향을 미치는 구체적인 전달 경로이자 작동 방식을 명시적으로 밝히고자 할 때 핵심적인 역할을 한다. 분석가가 단순히 "처치가 결과에 영향을 주었는가?"라는 현상 규명을 넘어 "어떻게, 그리고 어떤 경로를 통해 결과에 영향을 미쳤는가?"라는 메커니즘 차원의 질문에 답하기 위해 매개 분석(mediation analysis)을 도입한다. 인과 그래프(DAG) 관점에서 매개 구조는 다음과 같은 체인(chain) 구조로 시각화된다.

$$X \rightarrow M \rightarrow Y$$

여기서 $X$에서 $Y$로 전달되는 총 효과(Total Effect)는 매개변수 $M$을 거쳐서 전달되는 간접 효과(Indirect Effect)와, $M$을 거치지 않고 직접 도달하는 직접 효과(Direct Effect)의 두 가지로 세부 분해될 수 있다. 예를 들어, 한 기업이 새로운 직원 교육 프로그램(처치 $X$)을 도입하여 고객 만족도(결과 $Y$)를 높이고자 할 때, 프로그램 교육을 이수한 직원들의 서비스 전문성 수준(매개변수 $M$)은 중간 매개 역할을 수행한다. 이 경우 교육 프로그램이 고객 만족도에 미친 총 인과 효과는 전문성 상승을 통한 간접적인 기여(간접 효과)와, 신규 프로그램 도입 사실 자체로 인한 기업의 대외 이미지 향상이나 서비스 제공 속도 변화 등의 요인에 의해 발생하는 직접적인 기여(직접 효과)로 나눌 수 있다.

인과 추론 방법론에서 매개변수를 조건부화(통제)하게 되면, $X$에서 $M$을 거쳐 $Y$로 흘러가던 간접 인과 경로가 차단된다. 이를 통해 통제된 직접 효과(Controlled Direct Effect, CDE)나 자연 직접 효과(Natural Direct Effect, NDE) 등을 수학적으로 계산할 수 있다. 그러나 매개변수를 보정할 때에는 주의가 필요한데, 매개변수 $M$과 결과 변수 $Y$ 사이에 관찰되지 않은 [[Confounder]](교란변수)가 존재할 경우, $M$을 통제하는 순간 $X$와 $M$ 사이의 백도어 경로가 활성화되어 새로운 편향(overcontrolling bias 혹은 selection bias)을 낳을 수 있다. 따라서 인과적 매개 분석을 정확하게 실현하기 위해서는 이러한 잠재적 교란 요인들을 사전에 확실하게 규명하고 함께 통제해주어야 한다.

## 관계
- [[Structural Causal Model]] 상에서 경로상의 정보 흐름을 매개하는 체인(chain) 노드를 형성하며, 직접 효과와 간접 효과의 세밀한 구조적 분해를 가능케 한다.
- [[Confounder]]가 처치 이전 단계의 공통 원인이고 [[Collider]]가 처치 이후 단계의 공통 결과인 것에 반해, 매개변수는 인과 관계의 시간적·논리적 순서상 원인과 결과의 정중앙에 위치하여 효과를 매개한다.
- 매개변수를 조건부화할 때 그 자체와 결과 사이에 교란 요인이 있으면 백도어 경로가 활성화되어 마치 [[Collider]]를 잘못 조건부화했을 때와 같은 인위적 편향이 나타나므로 정교한 보정이 뒷받침되어야 한다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
