---
type: concept
title: Causal Representation Learning on Graphs
aliases: [그래프 인과 표현 학습]
domain: [ai]
tags: [표현학습, 그래프, 인과추론]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Graph Neural Network]]"]
relates_to: ["[[Causal Inference]]", "[[Causal Graph Neural Network]]", "[[Causal Abstraction on Graphs]]"]
---
# Causal Representation Learning on Graphs

> 그래프 데이터에서 관측된 노드 피처와 위상 구조 배후에 존재하는 내재적 인과 요인(Causal Factors)과 불변하는 인과 메커니즘을 식별하여, 가짜 상관관계(Spurious Correlation)에 왜곡되지 않는 저차원 특징 표현(Embedding)을 학습하는 기법.

Causal Representation Learning on Graphs는 전통적인 그래프 표현 학습이 직면한 일반화 성능의 한계를 극복하려는 최첨단 패러다임이다. 기존의 그래프 합성곱 신경망(GCN)이나 그래프 어텐션 네트워크(GAT) 등은 그래프 내의 유사한 노드끼리 연결되는 경향성인 그래프 동종 선호(Homophily)나 데이터 수집 시 발생하는 편향(Selection Bias)에 강하게 의존하여 임베딩을 생성한다. 이는 학습 데이터 분포와 다른 환경(Out-of-Distribution, OOD)에 모델이 배치되었을 때, 노드의 속성이 아니라 단지 가짜 지름길 패턴(Shortcut Correlations)에 의해 엉뚱한 결정을 내리게 만드는 원인이 된다. 예를 들어, 특정 의약품과 부작용 노드가 그래프 상에서 밀접한 분포를 보였으나 이것이 제3의 인구통계학적 교란 요인 때문이었다면, 학습된 신경망은 부작용의 진짜 원인이 무엇인지 인코딩하지 못한다.

이 패러다임은 세 가지 축을 중심으로 인과성 모델링을 임베딩 기하학에 융합한다. 첫째는 **인과 주입형 불변 표현 학습(Invariant Causal Prediction)**이다. 모델은 복수의 환경이나 도메인으로부터 얻은 그래프에서 구조가 변화해도 노이즈 사이에서 흔들리지 않고 특정 타깃 값을 올바르게 예측해 주는 '인과적 불변 특징'을 찾아내어 학습되도록 제한을 받는다. 둘째는 **얽힘 해제 표현 학습(Disentangled Representation Learning)**으로, 학습된 임베딩 벡터공간을 원인 성분과 교란(Confounder) 성분, 그리고 노이즈 성분으로 수학적으로 독립되도록 쪼갠다. 이로써 인과 효과 추정 시 교란 성분만을 따로 떼어내어 통제하는 것이 가능해진다. 셋째는 **반사실적 그래프 생성(Counterfactual Graph Generation)**이다. 실제 관측된 그래프 토폴로지에서 최소한의 엣지 조작을 통해 특정 변수의 개입이 가해진 반사실적 대안 그래프들을 생성해 내며, 이를 신경망의 대조 학습(Contrastive Learning)에 활용함으로써 그래프 위상의 강건한 특징 표현을 조율한다.

## 관계
- [[Graph Neural Network]]가 가진 귀납적 편향(Inductive Bias)을 보완하여 가짜 유사 연결 패턴 대신 인과 메커니즘을 물리적 표상 공간에 매핑한다.
- [[Causal Inference]]의 핵심 아이디어인 교란 요인 통제와 불변 인과성 개념을 벡터 공간 차원에서 실현한다.
- [[Causal Graph Neural Network]]에 강건하고 노이즈에 변동하지 않는 구조화된 특징 벡터를 입력값이나 잠재 공간으로 제공한다.
- [[Causal Abstraction on Graphs]]와 맞물려, 저수준의 복잡한 노드 특징에서 일관적인 매크로 인과관계를 설명하는 추상적 임베딩을 유도하는 수학적 기틀이 된다.

## 출처
- Schölkopf, B. et al. (2021). "Toward causal representation learning". Proceedings of the IEEE.
- Sui, Y. et al. (2022). "Causal attention for graph neural networks". KDD.
