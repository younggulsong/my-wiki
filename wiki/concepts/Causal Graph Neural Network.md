---
type: concept
title: Causal Graph Neural Network
aliases: [인과 그래프 신경망, Causal GNN]
domain: [ai]
tags: [그래프, 딥러닝, 인과추론]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Graph Neural Network]]"]
relates_to: ["[[Causal Inference]]", "[[Causal Representation Learning on Graphs]]", "[[Causal Reasoning over Knowledge Graphs]]"]
---
# Causal Graph Neural Network

> 그래프의 노드 메시지 패싱(Message Passing) 메커니즘 내에 구조적 인과 모형(SCM)의 제약조건과 개입 계산을 통합하여, 그래프 구조 위에서 직접적인 인과 효과를 추정하고 반사실적 시나리오를 예측할 수 있도록 설계된 심층신경망 아키텍처.

Causal Graph Neural Network(Causal GNN)는 심층 그래프 학습의 표현력과 인과 추론의 수리적 엄밀성을 결합한 고급 인공지능 모델 체계다. 기존의 [[Graph Neural Network]]는 본질적으로 대칭적이거나 방향성을 무시하는 무방향 그래프 혹은 고정된 전파 방향을 전제로 인접 행렬을 가중치 행렬과 곱하는 방식으로 작동한다. 이는 정보의 전파가 단순한 상관관계의 확산에 지나지 않음을 의미하며, 결과적으로 원인과 결과의 전후 관계를 혼동하거나 그래프 내부에 도사린 다수의 공통 원인으로 인한 편향을 그대로 학습하는 문제를 초래한다.

Causal GNN은 이러한 신경망 구조를 세 가지 핵심 설계를 통해 인과적으로 전면 개편한다. 첫째는 **메시지 패싱의 인과적 제한**이다. 그래프 상의 메시지 전파가 물리적인 인과 방향만을 따라서 이루어지도록 엣지의 지향성(Directionality)을 강제하며, 각 노드가 이웃으로부터 수신하는 메시지를 단순 합산하는 대신 부모 노드들로부터 받는 외생적 작용 변수로 간주하여 개별적인 함수적 관계식을 근사하도록 다층 퍼셉트론(MLP)의 결합을 설계한다. 둘째는 **GNN 학습 시의 백도어 조정(Backdoor Adjustment) 통합**이다. 그래프 위상 상의 고차원 교란 요인을 배제하기 위해, 노드 표현을 학습하는 목적 함수나 중간 레이어 단계에서 교란 요인 변수의 표상 공간을 강제로 직교화하거나 성향 점수(Propensity Score) 조정을 수행하여, 개입 효과인 $do$-연산을 신경망 내부 포워드 연산으로 근사해 낸다. 셋째는 **반사실적 보간 및 추정**이다. 그래프의 특정 특정 노드의 값을 바꿀 때 나머지 노드들의 잠재 변수 상태가 어떻게 연쇄적으로 변화할지를 예측하기 위해, 그래프 생성 모델(Generative Model)을 엮어 개입 하에서 재생성된 가상의 서브그래프 토폴로지를 예측하고 그 위에서 새로운 특징값을 통과시킨다.

이처럼 Causal GNN은 의약학 그래프에서의 최적 분자 결합 예측, 이상 거래 탐지에서의 인과적 도출, 복잡한 물리계 시뮬레이션 등 단순 상관 예측을 넘어 개입과 제어가 필요한 산업 영역에서 강력한 실용성을 입증하고 있다.

## 관계
- [[Graph Neural Network]] 아키텍처를 계승하되, 전파 행렬과 연산 로직에 물리적인 유방향 인과 흐름과 수학적 제한을 강제한다.
- [[Causal Inference]]의 핵심인 $do$-연산과 잠재 결과(Potential Outcome) 계산 메커니즘을 딥러닝 미분 가능 형태로 모델링하는 도구다.
- [[Causal Representation Learning on Graphs]]가 생성해 낸 인과적으로 분해된 노드 임베딩을 가공하고 전파하는 지식 연산망 역할을 한다.
- [[Causal Reasoning over Knowledge Graphs]]에서 대규모 온톨로지에 적용되는 인과 추론 연산을 최적화하고 다중 홉 인과 추론 경로의 확률 분포를 기계 학습으로 근사하게 돕는다.

## 출처
- Zhao, J. et al. (2022). "Learning Causal Graph Neural Networks for Out-of-Distribution Generalization". In Advances in Neural Information Processing Systems.
- Ma, J. et al. (2022). "De-biasing graph neural networks via causal intervention". WSDM.
