---
type: concept
title: Message Passing
aliases: [메시지 패싱, 정보 전파]
domain: [ai]
tags: [그래프, GNN, 딥러닝]
origin: commissioned
created: 2026-07-01
updated: 2026-07-01
builds_on: ["[[Graph Neural Network]]"]
relates_to: ["[[Message Function]]", "[[Adjacency Matrix]]", "[[Node Feature Matrix]]"]
---
# Message Passing

> 그래프 상의 각 노드가 이웃 노드들과 연결선(Edge)을 통해 정보를 주고받으며 자신의 특징 상태를 반복적으로 갱신하는 그래프 신경망(GNN)의 기본 학습 패러다임.

Message Passing(메시지 패싱)은 공간적 제약이 있는 그래프 데이터에서 특징을 추출하기 위해 제안된 현대 그래프 표현 학습의 표준 알고리즘 골격이다. Gilmer et al. (2017)의 MPNN(Message Passing Neural Network) 프레임워크로 정형화되었으며, 그래프 신경망들이 가진 공간적 컨볼루션 연산을 다음의 3단계 반복 루프로 형식화한다:

1. **메시지 생성 (Message)**: 각 이웃 노드가 연결선을 통해 전송할 정보 조각을 생성한다. 이는 [[Message Function]]을 통해 수행된다.
2. **메시지 집계 (Aggregation)**: 각 노드가 주변 이웃 노드들로부터 도착한 수많은 메시지들을 하나의 단일 표현으로 합산한다. 이 단계에서는 순서 불변성(Permutation Invariance)을 갖는 함수(Sum, Mean, Max 등)가 필수적으로 사용된다:
   $$\mathbf{a}_i^{(t+1)} = \bigoplus_{j \in \mathcal{N}(i)} \mathbf{m}_{ij}^{(t+1)}$$
3. **상태 갱신 (Update)**: 집계된 메시지 $\mathbf{a}_i^{(t+1)}$와 노드의 현재 특징 상태 $\mathbf{h}_i^{(t)}$를 결합하여 다음 시점의 노드 표현 $\mathbf{h}_i^{(t+1)}$을 도출하는 업데이트 함수(GRU, MLP 등)를 통과한다:
   $$\mathbf{h}_i^{(t+1)} = \text{Update}\left(\mathbf{h}_i^{(t)}, \mathbf{a}_i^{(t+1)}\right)$$

## 관계
- [[Graph Neural Network]]의 다양한 변형(GCN, GAT 등)은 이 메시지 패싱의 3대 단계(Message, Aggregate, Update)를 구체적으로 어떻게 정의하고 제한하느냐에 따라 갈라진다.
- [[Adjacency Matrix]]와 [[Node Feature Matrix]]의 행렬곱 연산($AX$)은 메시지를 단순 합산하여 이웃 정보로 노드를 갱신하는 가장 기초적인 메시지 패싱 연산의 행렬식 표현이다.
- [[Message Function]]을 호출하여 엣지에 담긴 특징까지 통과시킴으로써, 위상 구조에 속성 지식을 융합하는 강력한 전파 루프를 완성한다.

## 출처
- Gilmer, J. et al. (2017). "Neural Message Passing for Quantum Chemistry". ICML.
- Scarselli, F. et al. (2009). "The Graph Neural Network Model". IEEE Transactions on Neural Networks.
