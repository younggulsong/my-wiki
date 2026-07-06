---
type: concept
title: Confounder
aliases: [교란요인, 교란변수, Confounding Variable]
domain: [statistics, ai]
tags: [인과관계, 통계]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: []
relates_to: ["[[Causal Inference]]", "[[Potential Outcomes Framework]]", "[[Structural Causal Model]]", "[[Collider]]", "[[Mediator]]", "[[Confounder vs Collider]]"]
sources: ["[[(2025) Causal Inference with Large Language Model — A Survey]]"]
---
# Confounder

> 처치 변수(Treatment)와 결과 변수(Outcome) 모두에 직접적으로 공통된 원인으로 작용하여, 인과 관계가 없음에도 상관관계가 존재하는 것처럼 왜곡하거나 실제 인과 효과의 크기를 변형시키는 공통 원인(Common Cause) 변수.

교란요인은 관찰 데이터(observational data)로부터 신뢰할 수 있는 인과 효과를 추정하는 데 있어 가장 위협적인 존재다. 만약 분석 대상 변수들을 교란하는 요인이 존재함에도 이를 무시하고 분석할 경우, 처치와 결과 사이에 가짜 상관관계(spurious correlation)가 관찰되거나, 실제 효과보다 크거나 작게 편향(bias)된 결과를 얻게 된다. 예를 들어, 커피 소비량(처치)과 심장 질환 발생률(결과) 사이의 관계를 분석할 때 '흡연 여부'는 대표적인 교란변수다. 흡연자는 커피를 더 많이 마시는 경향이 있고 동시에 심장 질환에 걸릴 확률도 높다. 흡연을 통제하지 않은 채 단순 관찰 통계만 내면, 커피가 심장 질환을 유발한다는 잘못된 결론에 도달할 수 있다.

[[Structural Causal Model]](SCM)의 방향 비순환 그래프(DAG) 관점에서 교란 구조는 원인 $X$와 결과 $Y$, 그리고 교란변수 $C$ 간의 분기(fork) 구조로 표현된다.

$$X \leftarrow C \rightarrow Y$$

이 구조에서 $C$는 $X$와 $Y$ 사이에 인과 화살표의 방향과 반대로 연결된 우회 경로, 즉 **백도어 경로(backdoor path)**를 형성한다. 정보가 이 백도어 경로를 통해 흘러가기 때문에 $X$와 $Y$ 사이의 상관관계가 흐려지며, 이를 해결하기 위해 백도어 경로를 가로막는 조건부화(conditioning)가 필수적이다. [[Potential Outcomes Framework]]에서도 교란요인은 무작위 조치 할당(ignorability) 가정을 성립시키기 위해 반드시 보정해야 할 대상이며, 성향 점수 매칭이나 가중치 조절(IPW) 등의 통계적 조치를 통해 처치군과 대조군 사이의 교란요인 분포를 균일하게 맞추는 방식을 취한다. 반면, 분석 모델에서 교란요인을 [[Collider]](충돌변수)나 [[Mediator]](매개변수)와 혼동하여 잘못 통제할 경우에는 오히려 기존에 없던 편향이 새로 발생(selection bias 등)할 수 있어 인과 그래프를 기반으로 한 신중한 식별이 요구된다.

## 관계
- [[Causal Inference]] 및 [[Potential Outcomes Framework]]에서 추정의 정확성을 보장하기 위해 반드시 해결해야 할 최우선 교정 대상이다.
- [[Structural Causal Model]] 상에서 백도어 경로를 생성하는 원천이며, d-separation 규칙을 활용하여 어떤 변수를 통제해야 교란 편향이 제거되는지 엄밀하게 식별할 수 있다.
- [[Collider]]와는 정반대의 조작적 성질을 갖는다. 두 변수의 조건부화 작동 원리 차이는 [[Confounder vs Collider]]에서 자세히 다룬다.
- [[Mediator]]가 원인과 결과의 중간 단계($X \rightarrow M \rightarrow Y$)에 위치하는 반면, 교란요인은 원인보다 시점 및 논리상 앞서 존재하며 두 변수의 원인으로 작용한다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
