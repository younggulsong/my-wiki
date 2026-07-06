---
type: concept
title: Neural Tangent Kernel
aliases: [신경 탄젠트 커널, NTK]
domain: [ai]
tags: [딥러닝이론, 학습동역학, 커널방법, 최적화]
origin: commissioned
created: 2026-07-06
updated: 2026-07-06
builds_on: []
relates_to: ["[[Adaptive Gradient Balancing]]", "[[AI Co-Physics]]"]
sources: []
---
# Neural Tangent Kernel

> 뉴런의 폭(Width)이 무한대로 발산하는 무한 폭 신경망의 경사하강법 학습 거동을 선형 ODE 및 커널 회귀(Kernel Regression)로 치환하여 분석하는 이론적 프레임워크.

신경 탄젠트 커널(NTK)은 복잡한 심층 신경망의 비선형 학습 과정을 수학적으로 엄밀하게 분석하기 위해 고안되었다. 무한 폭 한계(Infinite-width limit)에서 신경망은 파라미터 공간에서 선형 근사가 가능해지며, 학습이 진행되더라도 커널 함수가 변하지 않고 초기화 시점의 값으로 고정(Kernel Freeze)된다. 이를 통해 비선형 훈련 과정을 닫힌 형식(Closed-form)의 선형 상미분 방정식(ODE)으로 엄밀하게 지배하고 해석할 수 있다.

## 수학적 정의

입력 $x, x'$에 대하여 파라미터 $\theta$를 가진 $L$층 신경망의 출력 $f_\theta(x)$의 신경 탄젠트 커널 $\Theta^{(L)}(x, x')$은 파라미터에 대한 출력 기울기(Gradient)의 내적으로 정의된다:
$$\Theta^{(L)}(x, x') = \sum_{\theta_i \in \theta} \frac{\partial f_\theta(x)}{\partial \theta_i} \frac{\partial f_\theta(x')}{\partial \theta_i} = \nabla_\theta f_\theta(x) \cdot \nabla_\theta f_\theta(x')^\top$$

경사하강법 하에서 모델 출력의 시간(연속 학습 스텝 $t$)에 따른 변화량은 NTK를 매개로 하는 선형 ODE로 표현된다:
$$\frac{d f_\theta(t, x)}{dt} = -\Theta_t(x, X) (f_\theta(t, X) - Y)$$
여기서 $X, Y$는 훈련 데이터셋이며, 무한 폭 한계에서는 $\Theta_t \approx \Theta_0$로 고정되어 선형 수렴성이 완벽하게 증명된다.

## 핵심 특징 및 역할

- **스펙트럴 편향(Spectral Bias) 규명**: NTK 행렬의 고유값(Eigenvalue) 분포를 분석하면 큰 고유값에 대응하는 저주파(완만한) 성분은 빠르게 학습되고, 작은 고유값에 대응하는 고주파(날카로운) 성분은 수렴이 매우 느리다는 사실이 수학적으로 증명된다.
- **PINN 가중치 조율 (Loss Balancing)**: 
  PINN 최적화 실패의 본질이 서로 다른 손실 항($L_{pde}$, $L_{bc}$)에 해당하는 NTK 고유값 스펙트럼의 극단적인 차이(Stiffness) 때문임을 밝혀냈다. 각 손실 구성 성분의 NTK 고유값 크기에 반비례하도록 손실 가중치($w$)를 동적으로 조정하여 모든 물리 조건이 균일한 속도로 수렴하도록 동기화하는 데 쓰인다.

## 관계
- PINN의 그래디언트 수렴 불균형을 극복하는 **[[Adaptive Gradient Balancing]]**의 이론적 뼈대이며, 이를 활용한 다중 물리 반도체 시뮬레이션 가속화 기법인 **[[AI Co-Physics]]** 최적화의 핵심 도구이다.

## 출처
- Jacot et al. (2018) "Neural Tangent Kernel: Convergence and Generalization in Neural Networks".
- Wang et al. (2022) "When and Why Pinns Fail to Train: A Neural Tangent Kernel Perspective".
