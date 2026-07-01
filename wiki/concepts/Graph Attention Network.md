---
type: concept
title: Graph Attention Network
aliases: [GAT]
domain: [ai]
tags: [GAT, GNN, 딥러닝]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Graph Neural Network]]"]
relates_to: ["[[Graph Convolutional Network]]", "[[Attention]]", "[[Multi-Head Attention]]"]
sources: []
---
# Graph Attention Network

> 어텐션(Attention) 메커니즘을 메시지 패싱에 내재화하여, 그래프 위상 구조에 의존하던 고정 가중치 대신 인접 노드 간 특징 벡터의 상호작용을 통해 동적인 연결 강도를 계산하는 그래프 신경망 아키텍처.

Graph Attention Network(GAT, Veličković et al. 2018)는 기존 [[Graph Convolutional Network]](GCN) 모델이 안고 있던 구조적 정적화(Staticization) 한계를 해소하기 위해 제안되었다. GCN은 노드 $i$가 이웃 노드 $j$로부터 메시지를 수집할 때 노드의 차수(Degree)만을 가중치 지표로 삼는다. 즉, 이웃 노드가 어떤 피처 상태인가는 전혀 고려하지 않는다. 이와 달리 GAT는 [[Attention]] 메커니즘을 로컬 그래프 구조에 적용(Masked Self-Attention)하여, 이웃 노드의 피처 중요도에 비례해 메시지의 흐름을 유연하게 조율한다.

GAT 레이어가 두 노드 $i$와 $j$ 사이의 주의 계수(Attention Coefficient) $\alpha_{ij}$를 동적으로 연산하는 과정은 다음과 같다. 먼저 입력 차원 $F$를 가진 노드 피처 벡터 $h_i$를 학습 가능한 가중치 매트릭스 $W \in \mathbb{R}^{F' \times F}$를 통해 사영한다. 두 노드의 선형 사영된 피처는 접합(Concatenation, $\|$)된 후 가중 벡터 $\mathbf{a} \in \mathbb{R}^{2F'}$와의 내적 연산을 거쳐 비선형 활성화 함수인 LeakyReLU를 통과한다:

$$e_{ij} = \text{LeakyReLU}\left(\mathbf{a}^T \left[W h_i \,\|\, W h_j\right]\right)$$

여기서 $e_{ij}$는 노드 $i$의 입장에서 이웃 노드 $j$의 피처가 주는 의미적 자극 강도를 의미한다. 이 자극 강도를 노드 $i$의 전체 이웃 $\mathcal{N}(i)$에 대해 비교 가능하도록 소프트맥스(Softmax) 함수를 적용하여 최종 정규화된 주의 가중치 $\alpha_{ij}$를 도출한다:

$$\alpha_{ij} = \frac{\exp\left(\text{LeakyReLU}\left(\mathbf{a}^T \left[W h_i \,\|\, W h_j\right]\right)\right)}{\sum_{k \in \mathcal{N}(i)} \exp\left(\text{LeakyReLU}\left(\mathbf{a}^T \left[W h_i \,\|\, W h_k\right]\right)\right)}$$

이렇게 얻은 동적 어텐션 계수 $\alpha_{ij}$를 사영된 이웃 특징 벡터 $W h_j$와 곱하여 가중 합산한 결과가 다음 레이어의 특징 벡터 $h_i^{(l+1)}$가 된다:

$$h_i^{(l+1)} = \sigma\left(\sum_{j \in \mathcal{N}(i)} \alpha_{ij} W h_j^{(l)}\right)$$

여기서 $\sigma$는 비선형 활성화 함수(예: ELU)다.

어텐션 연산의 안정성을 높이고 다중 특징 표현력을 보완하기 위해 GAT는 [[Multi-Head Attention]] 기법을 도입한다. $K$개의 독립적인 어텐션 헤드를 병렬 가동하여 학습하며, 중간 레이어에서는 각 헤드의 출력물을 길게 연결(Concatenation)하여 높은 표현력을 확보하고, 마지막 예측 레이어에서는 평균(Averaging)을 내어 예측의 노이즈를 제어한다.

중간 레이어 접합 공식:
$$h_i^{(l+1)} = \Vert_{k=1}^{K} \sigma\left(\sum_{j \in \mathcal{N}(i)} \alpha_{ij}^k W^k h_j^{(l)}\right)$$

최종 레이어 평균 공식:
$$h_i^{(l+1)} = \sigma\left(\frac{1}{K} \sum_{k=1}^{K} \sum_{j \in \mathcal{N}(i)} \alpha_{ij}^k W^k h_j^{(l)}\right)$$

GAT는 노드 피처에 의존해 동적으로 가중치를 설정하므로, 그래프의 위상이 학습 도중이나 추론 시점에 완전히 달라지거나 학습 시 보지 못한 낯선 서브그래프를 마주하는 귀납적 학습(Inductive Learning) 태스크에서도 뛰어난 범용 성능을 보인다.

## 관계
- [[Graph Neural Network]]는 GAT의 광의적 프레임워크이며, GAT는 이 계열에서 동적 주의 분포 제어(Attention distribution control)를 설계한 가장 표준화된 형태다.
- [[Graph Convolutional Network]]는 이웃 결합 가중치가 데이터 위상 구조에 묶여 정적이지만, GAT는 피처 상호작용에 의해 가중치가 동적으로 변경되는 발전적 성향을 띤다.
- [[Attention]]과 [[Multi-Head Attention]]은 GAT가 노드 정보의 동적 집계를 처리하기 위해 차용하여 그래프 공간 영역에 이식한 핵심 메커니즘이다.

## 출처
- Veličković, P., et al. (2018). "Graph attention networks." *International Conference on Learning Representations (ICLR)*.
- Vaswani, A., et al. (2017). "Attention is all you need." *Advances in Neural Information Processing Systems (NeurIPS)*, 30.
