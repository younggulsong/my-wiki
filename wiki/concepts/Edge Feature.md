---
type: concept
title: Edge Feature
aliases: [엣지 특징, 엣지 속성, Edge Attribute, Edge Feature Vector]
domain: [ai]
tags: [그래프, GNN, 딥러닝]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: []
relates_to: ["[[Adjacency Matrix]]", "[[Node Feature Matrix]]", "[[Graph Neural Network]]"]
---
# Edge Feature

> 그래프 상에서 노드와 노드를 연결하는 연결선(Edge)이 갖는 고유한 다차원의 속성이나 특성(Feature) 벡터.

Edge Feature(엣지 특징)는 관계 지향 그래프 모델에서 관계의 존재 여부나 단순 가중치를 넘어, 관계가 지닌 고유하고 구체적인 특질들을 컴퓨터가 학습할 수 있도록 벡터 형태로 정규화한 것이다. 일반적으로 인접 행렬([[Adjacency Matrix]])의 각 원소 $A_{ij}$가 1차원 스칼라 실수 값을 가지는 것과 달리, 엣지 특징이 반영된 구조에서는 $A_{ij}$ 자체가 특징 차원 $d$를 지닌 벡터 $\mathbf{e}_{ij} \in \mathbb{R}^d$ 로 확장된다.

실제 비즈니스 및 과학 그래프에서 엣지 특징은 매우 다채롭게 대입된다:
- **금융 거래 네트워크**: 고객 노드와 상점 노드를 잇는 결제 엣지에 `[결제 액수, 거래 발생 시간, 할부 정보, 이상 탐지 스코어]` 같은 수치 벡터를 주입한다.
- **분자 및 화합물 그래프**: 원자 노드들을 잇는 화학 결합 엣지에 `[단일/이중/삼중 결합 여부, 방향족성 여부, 결합 길이]` 등의 벡터를 인코딩한다.
- **다중 관계 지식 그래프**: 노드 쌍 사이의 다중 관계 여부를 나타내는 멀티-핫 벡터(Multi-hot Vector) 형태로 설계된다.

메시지 패싱 신경망(MPNN) 등 고성능 그래프 모델은 이 엣지 특징을 전파 루프 내부의 연산자로 끌어들인다. 다음은 엣지 특징을 반영하는 대표적인 메시지 함수 공식이다:

$$\mathbf{m}_{ij}^{(l)} = \text{Message}\left(\mathbf{h}_i^{(l)}, \mathbf{h}_j^{(l)}, \mathbf{e}_{ij}\right)$$

여기서 노드 $j$에서 노드 $i$로 전달되는 메시지 $\mathbf{m}_{ij}^{(l)}$는 단순히 발신지 노드 벡터 $\mathbf{h}_j^{(l)}$와 수신지 노드 벡터 $\mathbf{h}_i^{(l)}$뿐만 아니라, 이 둘 사이에 정의된 엣지 특징 벡터 $\mathbf{e}_{ij}$를 공유 입력값으로 받아 신경망 레이어를 통과한다. 이를 통해 관계가 내포한 도메인 특성이 소실 없이 학습 과정 전반에 정밀하게 투영된다.

## 관계
- [[Adjacency Matrix]]의 개별 셀 원소에 대입되어 행렬을 3차원 관계형 텐서 $\mathcal{A} \in \mathbb{R}^{N \times N \times d}$ 로 변환하고 엣지 속성 맵을 구축한다.
- [[Node Feature Matrix]]와 함께 딥러닝 그래프 아키텍처의 핵심 원천 데이터로 작용하여, 단순 위상 구조를 풍부한 속성망으로 고도화한다.
- [[Graph Neural Network]] 내부의 메시지 빌딩 함수에 입력 연산자로 통합되어, 연결의 세부 의미와 물리량에 기반한 전파를 실현한다.

## 출처
- Gilmer, J. et al. (2017). "Neural Message Passing for Quantum Chemistry". ICML.
- Battaglia, P. W. et al. (2018). "Relational inductive biases, deep learning, and graph networks". arXiv preprint.
