---
type: concept
title: Knowledge Graph Embedding
aliases: [KGE, 지식 그래프 임베딩]
domain: [ai]
tags: [지식그래프, KGE, 딥러닝]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Knowledge Graph]]"]
relates_to: ["[[TransE]]", "[[RotatE]]", "[[Graph Neural Network]]", "[[Embedding]]"]
sources: []
---
# Knowledge Graph Embedding

> 지식 그래프의 이산적인 엔티티(노드)와 관계(엣지)를 저차원의 연속적인 벡터 공간(임베딩 공간)으로 매핑하여 그래프의 위상 구조와 시맨틱 관계를 보존하는 표현 학습 기법.

Knowledge Graph Embedding(KGE)은 심볼릭하고 불연속적인 그래프 표현인 지식 그래프를 딥러닝 기반의 연속적인 수학 연산 프레임워크와 결합해 주는 가교 역할을 한다. 지식 그래프의 노드는 헤드 엔티티(Head Entity, $h$)와 테일 엔티티(Tail Entity, $t$)로 정의되며, 이들을 잇는 엣지는 관계(Relation, $r$)로 규정된다. KGE의 목표는 각 삼중항 $(h, r, t)$가 지식 그래프 내에서 참일 때 임베딩 공간 상의 벡터 $\mathbf{h}, \mathbf{r}, \mathbf{t}$가 사전에 정의된 점수 함수(Scoring Function) $f_r(h, t)$ 하에서 높은 점수(혹은 낮은 거리 비용)를 획득하고, 거짓일 때는 낮은 점수를 얻도록 파라미터를 최적화하는 것이다.

KGE 모델들은 점수 함수를 어떻게 정의하느냐에 따라 크게 몇 갈래의 패밀리로 분류된다.

1. **병진 기반 모델(Translation-based Models)**: 관계를 다차원 공간 상의 병진(이동) 벡터로 해석한다. 헤드 임베딩에 관계 임베딩을 더하면 테일 임베딩에 가까워진다는 가정인 $\mathbf{h} + \mathbf{r} \approx \mathbf{t}$를 축으로 삼는다. 가장 대표적인 초기 모델이 [[TransE]]이다.
2. **시맨틱 매칭 모델(Semantic Matching Models)**: 텐서 분해(Tensor Factorization) 기법에 기인하여 헤드와 테일 벡터 간의 다중 선형 곱을 통해 관계의 의미론적 유사도를 계산한다. 대표적으로 이중 선형 점수 함수인 $\mathbf{h}^T \text{diag}(\mathbf{r}) \mathbf{t}$를 활용하는 DistMult나 복소수 평면에서 대칭성과 반대칭성을 보존하는 ComplEx 등이 이에 해당한다.
3. **회전 기반 모델(Rotation-based Models)**: 관계를 복소수 공간 내에서의 회전 변환으로 취급하여, 헤드 임베딩을 관계 방향으로 회전시켰을 때 테일 임베딩에 정렬되도록 구성한다. 대표 모델인 [[RotatE]]가 이 범주에 속한다.
4. **신경망 기반 모델(Neural Network-based Models)**: 단순 선형대수 연산 대신 컨볼루션 레이어(예: ConvE)나 그래프 신경망(예: R-GCN)을 활용하여 엔티티와 관계의 깊은 특징적 결합 상호작용을 학습한다.

KGE를 통해 학습된 벡터는 차원 축소와 일반화 성능이 뛰어나, 그래프 내부의 결손된 지식을 찾아내는 링크 예측(Link Prediction), 노드 매칭을 수행하는 엔티티 정렬(Entity Alignment), 지식 기반의 질문 답변(KBQA) 등 다양한 다운스트림 기계 학습 태스크에서 핵심 피처로 동작한다.

## 관계
- [[Knowledge Graph]]는 KGE의 원천 데이터 역할을 하며, KGE는 이 지식 그래프의 논리적 연결 구조를 수치적 형태로 부호화한다.
- [[TransE]]는 KGE의 가장 단순하면서도 기념비적인 최초의 기하학적 병진 기반 임베딩 알고리즘이다.
- [[RotatE]]는 TransE가 표현하지 못하던 다양한 수학적 관계 패턴을 복소수 회전 매핑으로 완결 지은 현대 KGE 모델이다.
- [[Graph Neural Network]]는 그래프 상의 이웃 노드 전파 메커니즘을 중점적으로 학습하며, KGE는 삼중항의 시맨틱 유효성 판단에 집중하는 특성이 있어 두 기법은 종종 하이브리드 아키텍처로 병합된다.
- [[Embedding]]은 일반적인 고차원 이산 데이터를 저차원 밀집 벡터로 변환하는 일반적인 머신러닝 기법으로, KGE는 그래프 구조 전용 임베딩의 하위 범주다.

## 출처
- Wang, Q., et al. (2017). "Knowledge graph embedding: A survey of approaches and applications." *IEEE Transactions on Knowledge and Data Engineering*, 29(12), 2724-2743.
- Ji, S., et al. (2021). "A survey on knowledge graphs: Representation, acquisition, and applications." *IEEE Transactions on Neural Networks and Learning Systems*, 33(2), 494-514.
