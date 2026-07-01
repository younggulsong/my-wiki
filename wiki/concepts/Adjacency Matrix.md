---
type: concept
title: Adjacency Matrix
aliases: [인접 행렬, Adjacency Representation]
domain: [ai, mathematics]
tags: [그래프, 수학, GNN]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: []
relates_to: ["[[Node Feature Matrix]]", "[[Edge Feature]]", "[[Graph Neural Network]]"]
---
# Adjacency Matrix

> 그래프에서 노드와 노드 사이의 연결 관계(Edge)를 격자 형태의 2차원 배열로 나타낸 행렬 표현식.

Adjacency Matrix(인접 행렬) $A \in \mathbb{R}^{N \times N}$은 그래프 $G = (V, E)$의 대수적 구조를 선형대수학 연산으로 연결하는 기본 도구다. 행과 열은 그래프 내의 개별 노드들($N = |V|$)에 대응되며, 각 원소 $A_{ij}$의 값은 노드 $i$와 노드 $j$ 사이의 연결 정보가 채워진다. 연결 여부만을 다루는 무방향/바이너리 그래프에서는 단순히 연결 시 $A_{ij} = 1$, 미연결 시 $A_{ij} = 0$인 대칭 행렬 형태를 띤다.

그래프가 고도화됨에 따라 인접 행렬의 수식적 원소들은 다양하게 대입 및 확장된다:
1. **유방향 그래프(Directed Graph)**: 인과관계나 흐름의 지향성을 반영하기 위해 $A_{ij} \neq A_{ji}$가 성립하는 비대칭 행렬로 모델링된다.
2. **가중치 그래프(Weighted Graph)**: 두 노드 사이의 결합 강도, 통신 대역폭, 물리적 거리를 원소값 $A_{ij} = w_{ij}$로 주어 단순 구조를 실재적인 수치망으로 환원한다.
3. **엣지 특징(Edge Features)으로의 확장**: 현대 딥러닝 그래프 AI에서는 인접 행렬의 원소 $A_{ij}$가 스칼라가 아닌 벡터 $\mathbf{e}_{ij} \in \mathbb{R}^d$ 또는 고차원 텐서 구조를 취할 수 있다. 이로 인해 인접 행렬 전체는 $\mathcal{A} \in \mathbb{R}^{N \times N \times d}$ 차원의 3차원 텐서로 정의되어 그래프 상의 모든 관계별 상호작용 속성을 완벽히 포착한다.

## 관계
- [[Node Feature Matrix]]와 곱해져 GNN 내에서 이웃 노드들의 정보를 공간적으로 집계하고 전파(Message Passing)하는 토대가 된다.
- [[Edge Feature]]가 존재할 경우, 인접 행렬의 원소는 단순 결합 강도 스칼라에서 속성 벡터 $\mathbf{e}_{ij}$로 변환되어 고차원 텐서 인접 맵을 이룬다.
- [[Graph Neural Network]] 연산의 기본 가중 전파 행렬로 기능하지만, 교란 요인 보정이 필요할 때는 인접 행렬의 가중치가 조정되거나 절단되기도 한다.

## 출처
- Bondy, J. A., & Murty, U. S. R. (1976). "Graph Theory with Applications". Macmillan.
- Kipf, T. N., & Welling, M. (2017). "Semi-Supervised Classification with Graph Convolutional Networks". ICLR.
