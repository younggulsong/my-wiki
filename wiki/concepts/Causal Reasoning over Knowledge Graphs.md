---
type: concept
title: Causal Reasoning over Knowledge Graphs
aliases: [지식 그래프 상의 인과 추론]
domain: [ai]
tags: [인과추론, 지식그래프, reasoning]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Causal Knowledge Graph]]"]
relates_to: ["[[Do-Calculus]]", "[[Causal Graph Neural Network]]", "[[Neuro-Symbolic Causal AI]]"]
---
# Causal Reasoning over Knowledge Graphs

> [[Causal Knowledge Graph]]의 구조적 토폴로지와 매개변수 정보를 바탕으로 관측(Observation), 개입(Intervention), 반사실(Counterfactual) 쿼리를 수행하여 그래프 상의 변수 간 인과적 인과 효과를 추정하고 경로를 추적하는 계산적 추론 기법.

Causal Reasoning over Knowledge Graphs는 주디아 펄의 인과 사다리(Ladder of Causation) 계층을 그래프 위상 구조 위에서 계산적으로 구현하는 추론 방식이다. 종래의 지식 그래프는 노드와 노드 사이의 최단 경로를 탐색하거나 관계 벡터의 합성을 통해 질의에 응답해 왔으나, 이는 연관 관계(Rung 1)에만 머무르는 한계가 있었다. 본 추론 패러다임은 그래프가 보유한 방향성과 인과 방정식을 적극 활용하여, 시스템에 미치는 동역학적 변화와 일어나지 않은 과거의 사건에 대해 답을 도출한다.

인과 사다리의 작동 방식은 지식 그래프 상에서 다음과 같이 수리적으로 표현된다.
- **Rung 1: 관측 (Observation)**: 특정 노드가 활성화되었을 때 다른 노드가 가질 상태의 단순 조건부 확률인 $P(Y | X = x)$를 추정한다. 이는 그래프의 활성 경로(Active Path)를 따라 확률 질량을 전파하는 일반적인 전파 알고리즘으로 수행된다.
- **Rung 2: 개입 (Intervention)**: 특정 노드 $X$에 외생적으로 자극을 가해 강제로 값을 설정했을 때 전체 네트워크가 받는 인과적 영향인 $P(Y | do(X = x))$를 계산한다. 이때 그래프 토폴로지 상에서 원인 변수 $X$로 들어오는 모든 들어오는 엣지(Incoming Edges)를 인위적으로 삭제하는 그래프 절단 수술을 감행하며, 이를 통해 $X$의 부모 노드로 인해 발생하는 교란 경로(Backdoor Path)를 완전히 차단한 후 인과적 효과를 계산한다. 이 과정에서 [[Do-Calculus]] 대수학을 활용해 개입 쿼리를 관측 가능한 조건부 확률식으로 환원한다.
- **Rung 3: 반사실 (Counterfactual)**: 이미 $X = x'$, $Y = y'$로 실현된 관측 하에서, 만약 과거에 $X$의 값을 $x$로 바꾸었더라면 $Y$는 어떻게 되었을지(즉, $P(Y_{X=x} | X=x', Y=y')$)를 추론한다. 이는 (1) 현재 관측값을 기반으로 그래프 내의 관측되지 않은 고유 노이즈 변수 $U$를 역추적하는 **Abduction**, (2) 대상 변수 $X$의 구조 방정식을 $X = x$로 고정하는 **Action**, (3) 변형된 방정식과 고유 노이즈 $U$를 결합해 타깃 노드 $Y$의 값을 재산출하는 **Prediction**의 3단계로 이루어진다.

특히 수만 개 이상의 이기종 노드로 이루어진 대형 그래프의 경우, 모든 구조 방정식을 완벽히 정의할 수 없기 때문에 백도어 기준(Backdoor Criterion)이나 프론트도어 기준(Frontdoor Criterion)을 충족하는 부분 토폴로지 경로를 식별하여 국소적인 부분 공간 안에서 인과 효과를 추정하는 경로 기반 인과 추론 기술이 적극적으로 도입되고 있다.

## 관계
- [[Causal Knowledge Graph]]를 정적인 데이터 저장이 아닌 동적인 질의 응답 및 의사결정 시뮬레이션 시스템으로 변환하는 엔진이다.
- [[Do-Calculus]]는 이 기법이 개입 및 반사실 연산을 수행할 때 그래프 절단과 식 식별 가능성(Identifiability)을 판정하기 위해 적용하는 도구 수학이다.
- [[Causal Graph Neural Network]]는 그래프 메시지 패싱 과정에서 이 기법이 산출하고자 하는 개입 효과를 미분 가능한 형태로 계산하고 근사하도록 아키텍처적으로 내재화한다.
- [[Neuro-Symbolic Causal AI]] 내에서 기호적 규칙과 온톨로지를 바탕으로 도출된 인과적 제약조건을 기반으로 엄밀한 삼단논법적 인과 추론을 수행하는 심볼릭 축을 이룬다.

## 출처
- Pearl, J. (2009). "Causality: Models, Reasoning, and Inference". Cambridge University Press.
- Shpitser, I., & Pearl, J. (2008). "Complete identification methods for the causal hierarchy". Journal of Machine Learning Research.
