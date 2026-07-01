---
type: concept
title: RotatE
aliases: [Rotation Embeddings]
domain: [ai]
tags: [지식그래프, KGE, RotatE]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Knowledge Graph Embedding]]"]
relates_to: ["[[TransE]]"]
sources: []
---
# RotatE

> 지식 그래프의 관계를 복소수 공간(Complex Space) 상에서 헤드 엔티티에서 테일 엔티티로의 회전 변환으로 정의하여 다형적인 관계 패턴들을 통합 표현할 수 있게 설계된 회전 기반 지식 그래프 임베딩 알고리즘.

RotatE(Sun et al., 2019)는 [[TransE]]를 비롯한 초기 KGE 모델들이 지식 그래프 내의 복잡한 논리적 관계 형태들을 완전히 포착하지 못한다는 이론적 결함을 해결하기 위해 고안되었다. 지식 그래프의 관계는 크게 대칭성(Symmetry), 반대칭성(Antisymmetry), 역관계(Inversion), 합성관계(Composition) 등의 수학적 성질을 띠는데, RotatE는 복소 벡터 공간 $\mathbb{C}^d$을 빌려 이 네 가지 핵심 관계 유형을 하나의 유기적 기하 구조 하에서 증명하고 학습할 수 있음을 규명하였다.

수학적으로 헤드 엔티티와 테일 엔티티는 복소 벡터 $\mathbf{h}, \mathbf{t} \in \mathbb{C}^d$로 매핑된다. 관계 $\mathbf{r} \in \mathbb{C}^d$은 각 원소의 절대값 크기가 $1$인 회전 연산자(Unit Complex Number)로 제약된다. 즉, 모든 차원 $i$에 대해 $|r_i| = 1$이며, 오일러 공식을 통해 $r_i = e^{i\theta_{r,i}}$로 표현된다. 삼중항 $(h, r, t)$가 성립할 때 임베딩 공간에서의 관계식은 아다마르 곱(Hadamard Product, 원소별 곱셈 $\circ$)을 사용하여 다음과 같이 설정된다:

$$\mathbf{t} \approx \mathbf{h} \circ \mathbf{r}$$

각 차원별로 풀어서 서술하면, 테일 임베딩의 각 성분 $t_i$의 위상각(Phase angle)은 헤드의 위상각 $h_i$에 관계 위상각 $\theta_{r,i}$만큼 회전 변환을 가한 값인 $t_i \approx h_i e^{i\theta_{r,i}}$이 된다. 이에 따른 점수 함수 $f_r(h, t)$는 두 복소 벡터 간의 유클리드 거리를 측정하여 음의 값으로 치환한 형태로 정의된다:

$$f_r(h, t) = -\|\mathbf{h} \circ \mathbf{r} - \mathbf{t}\|$$

RotatE가 네 가지 논리적 관계를 푸는 기하학적 메커니즘은 다음과 같다:
- **대칭성 (Symmetry)**: 관계 $r$이 대칭(예: $h \xrightarrow{r} t \land t \xrightarrow{r} h$)이라면, 두 번 회전하여 제자리로 돌아와야 하므로 $\mathbf{r} \circ \mathbf{r} = \mathbf{1}$이 성립한다. 즉, 위상각 $\theta_{r,i}$가 $0$ 또는 $\pi$가 된다.
- **반대칭성 (Antisymmetry)**: 관계 $r$이 대칭이 아니라면(예: $h \xrightarrow{r} t \land \neg(t \xrightarrow{r} h)$) $\mathbf{r} \circ \mathbf{r} \neq \mathbf{1}$로 표현하며, 위상각은 $0$ 또는 $\pi$ 이외의 값을 갖는다.
- **역관계 (Inversion)**: 관계 $r_1$과 $r_2$가 서로 역관계(예: 부모와 자식)라면, 한쪽 방향의 회전은 반대 방향의 회전과 상쇄되어야 하므로 $\mathbf{r}_2 = \bar{\mathbf{r}}_1$(켤레복소수)이 된다. 즉, 위상각이 $\theta_{r_2,i} = -\theta_{r_1,i}$가 된다.
- **합성관계 (Composition)**: 관계 $r_3$이 두 관계 $r_1$과 $r_2$의 결합(예: 할아버지는 아버지의 아버지)이라면, 순차적인 두 번의 회전량이 합성 회전량과 같아져야 하므로 $\mathbf{r}_3 = \mathbf{r}_1 \circ \mathbf{r}_2$가 되고 위상각은 $\theta_{r_3,i} = \theta_{r_1,i} + \theta_{r_2,i}$가 된다.

추가적으로 RotatE는 훈련 효율을 비약적으로 높이기 위해 자가 대조 부정 샘플링(Self-adversarial Negative Sampling) 기법을 제안하였다. 이는 현재 학습 상태에서 참 삼중항과 유사하여 오분류하기 쉬운 곤란한 부정 샘플(Hard Negative Samples)에 더 높은 확률적 가중치를 부여하는 확률 분포 기반의 소프트맥스 손실 함수 계산법으로, 모델의 수렴 속도와 변별 한계를 획기적으로 향상시켰다.

## 관계
- [[Knowledge Graph Embedding]] 체계에서 RotatE는 복소 기하학을 적용하여 의미적 완성도를 극대화한 핵심 축을 구성한다.
- [[TransE]]는 임베딩 공간의 선형 평행 이동에만 의존하여 다중 관계 및 대칭 관계 표현이 붕괴하였으나, RotatE는 위상 공간 회전을 도입해 이를 명쾌하게 구제하였다.

## 출처
- Sun, Z., Deng, Z. H., Nie, J. Y., & Tang, J. (2019). "Rotate: Knowledge graph embedding by relational rotation in complex space." *International Conference on Learning Representations (ICLR)*.
