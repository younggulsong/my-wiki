---
type: concept
title: Graph Convolutional Network
aliases: [GCN]
domain: [ai]
tags: [GCN, GNN, 딥러닝]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Graph Neural Network]]"]
relates_to: ["[[Graph Attention Network]]", "[[Embedding]]"]
sources: []
---
# Graph Convolutional Network

> 그래프 스펙트럴 컨볼루션(Spectral Graph Convolution) 연산을 공간 영역에서 효율적으로 계산할 수 있도록 1차 국소 근사(First-order Localized Approximation)하여 구현한 공간-주파수 하이브리드 그래프 신경망 모델.

Graph Convolutional Network(GCN, Kipf & Welling 2017)는 그래프 구조의 데이터 상에서 이미지의 합성곱(Convolution)과 유사한 가중치 공유 및 특징 추출 기법을 실현한다. 이미지 합성곱은 고정된 3x3 필터가 격자 공간 위를 슬라이딩하며 동작하지만, 그래프는 이웃의 위상이 노드마다 다르므로 고정된 그리드 필터를 쓸 수 없다. GCN은 그래프 푸리에 변환(Graph Fourier Transform)에 기반한 그래프 라플라시안(Graph Laplacian) 주파수 필터링 수식을 테일러 전개 형태로 1차 근사하여, 결과적으로 공간 상의 직접적인 1-홉(1-hop) 이웃 노드 간 메시지 가중 집합 연산으로 합성곱을 재정의하였다.

GCN 레이어의 수치적 전파 공식(Propagation Rule)은 다음과 같이 우아한 행렬 곱셈 형태로 정의된다:

$$H^{(l+1)} = \sigma\left(\tilde{D}^{-1/2} \tilde{A} \tilde{D}^{-1/2} H^{(l)} W^{(l)}\right)$$

여기서 각 기호의 정의와 논리적 역할은 다음과 같다:
- $H^{(l)} \in \mathbb{R}^{N \times d}$: $l$번째 레이어에서 $N$개 노드들의 $d$차원 특징 행렬.
- $W^{(l)} \in \mathbb{R}^{d \times d'}$: 학습 가능한 레이어별 가중치 매트릭스.
- $\sigma$: 비선형 활성화 함수 (주로 ReLU).
- $\tilde{A} = A + I_N$: 인접 행렬 $A$에 단위 행렬 $I_N$을 더한 행렬. 단순히 이웃 정보만 더하면 정작 자기 자신의 정보($H_v$)가 손실되므로, 자가 루프(Self-loop)를 인위적으로 추가하여 자기 자신의 기존 임베딩 특징을 전파 연산에 보존한다.
- $\tilde{D}$: $\tilde{A}$의 각 노드 차수(Degree)를 대각 원소로 갖는 대각 행렬 ($\tilde{D}_{ii} = \sum_{j} \tilde{A}_{ij}$).
- $\tilde{D}^{-1/2} \tilde{A} \tilde{D}^{-1/2}$: **대칭 정규화된 인접 행렬 (Symmetric Normalized Adjacency Matrix)**.

대칭 정규화를 수행하는 이유는 그래프 위상 상 노드들의 연결 밀도 차이가 극심하기 때문이다. 만약 정규화 없이 $\tilde{A} H$ 연산을 가하면 차수가 매우 높은 허브(Hub) 노드는 메시지를 지나치게 많이 모아 특징 벡터의 값이 기하급수적으로 폭발하고, 차수가 낮은 리프(Leaf) 노드는 신호가 소실되는 심각한 불균형이 초래된다. GCN은 헤드 노드 $v$와 테일 노드 $u$의 차수인 $\tilde{D}_{vv}$와 $\tilde{D}_{uu}$의 기하평균 분모인 $\frac{1}{\sqrt{\tilde{D}_{vv}\tilde{D}_{uu}}}$를 전파 가중치로 활용하여, 노드 규모에 상관없이 안정적으로 연산이 수렴하도록 돕는다.

GCN의 강점은 모든 노드의 이웃 전파 연산을 대규모 스파스 행렬 곱셈 연산 하나로 병렬 처리할 수 있어 학습 효율이 극대화된다는 점이다. 그러나 한계점도 명확하다. 대칭 정규화 행렬 $\tilde{D}^{-1/2} \tilde{A} \tilde{D}^{-1/2}$은 오직 그래프의 정적 구조(차수)에 의해서만 결정되므로, 노드의 구체적인 내부 피처 값의 변화에 능동적으로 반응하여 엣지 가중치를 조절하지 못한다. 이 구조적 정적 가중치 한계를 돌파하기 위해 메시지 패싱 시 피처 상호작용에 따라 가중치를 동적으로 도출하는 [[Graph Attention Network]]가 제안되었다.

## 관계
- [[Graph Neural Network]]는 GCN의 모태가 되는 범용 아키텍처이며, GCN은 이 중 공간 합성곱 사상을 최초로 수학적으로 보편화한 모델이다.
- [[Graph Attention Network]]는 GCN의 고정된 대칭 차수 정규화 가중치 계산법을 비판하고, 어텐션을 통해 노드 피처 기반의 동적 엣지 가중치를 학습하도록 개량한 모델이다.

## 출처
- Kipf, T. N., & Welling, M. (2017). "Semi-supervised classification with graph convolutional networks." *International Conference on Learning Representations (ICLR)*.
- Defferrard, M., Bresson, X., & Vandergheynst, P. (2016). "Convolutional neural networks on graphs with fast localized spectral filtering." *Advances in Neural Information Processing Systems (NeurIPS)*, 29, 3844-3852.
