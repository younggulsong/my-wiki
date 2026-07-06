---
type: concept
title: Adaptive Gradient Balancing
aliases: [적응형 그래디언트 밸런싱, 그래디언트 밸런싱, GradNorm]
domain: [ai]
tags: [최적화, 기계학습, PINN, 손실함수]
origin: commissioned
created: 2026-07-05
updated: 2026-07-05
builds_on: []
relates_to: ["[[AI Co-Physics]]", "[[Neural Tangent Kernel]]"]
sources: []
---
# Adaptive Gradient Balancing

> 다중 목적 손실 함수를 학습할 때 특정 손실 항의 그래디언트가 지배적이 되는 그래디언트 병리(Gradient Pathology) 현상을 해결하기 위해 역전파 그래디언트 흐름의 밸런스를 맞춰 손실 가중치($w$)를 동적으로 제어하는 최적화 기법.

PINN(Physics-Informed Neural Network)과 같은 물리-기계학습 융합 모델은 정상 상태 미분 방정식 잔차($L_{pde}$), 경계 조건 오차($L_{bc}$), 실측 데이터 오차($L_{data}$) 등 여러 손실 항의 가중합을 최소화해야 한다. 그러나 각 손실 항의 물리적 스케일과 그래디언트 강도가 극단적으로 차이 날 경우, 특정 물리 조건만 만족하고 경계 조건은 무시하는 불균형 학습이 일어나게 된다. 적응형 그래디언트 밸런싱은 학습 스텝마다 역전파 그래디언트의 크기를 실시간 연산하여, 모든 손실 항이 가중치 업데이트에 공평하게 기여하도록 조율한다.

## 핵심 기법

1. **그래디언트 노름 어닐링 (Gradient Norm Annealing)**:
   매 에포크(Epoch) 혹은 스텝마다 가중치 $\theta$에 대한 각 손실 함수의 그래디언트 최댓값과 평균 크기를 측정하고, 특정 기준 손실(예: $L_{pde}$)의 스케일에 맞춰 가중치 $w_i$를 동적으로 업데이트한다:
   $$\hat{w}_{i}^{(k)} = \frac{\max_{\theta} | \nabla_\theta L_{ref} |}{\overline{| \nabla_\theta w_i L_i |}}$$

2. **[[Neural Tangent Kernel|NTK (Neural Tangent Kernel)]] 기반 밸런싱**:
   신경망 최적화 과정에서 각 손실 항에 대응하는 NTK 행렬의 고유값(Eigenvalue) 분포를 계산하여, 각 손실 영역에서의 학습 수렴 속도(Learning Dynamics)가 기하학적으로 일치하도록 가중치 스케일을 정밀 동기화한다.

3. **GradNorm**:
   각 손실 그래디언트의 $L_2$ 노름을 타깃 노름(전체 평균 노름 및 손실의 상대적 감소율)과 동기화하기 위해, 손실 가중치 $w_i$ 자체를 별도의 역전파 최적화 파라미터로 두어 메타 최적화를 가하는 방식이다.

## 관계
- 물리학 기반 딥러닝인 **[[AI Co-Physics]]** 및 PINN 아키텍처에서 다중 물리 지배 방정식과 복잡한 경계 조건 간의 Gradient Pathology 수렴 실패 장벽을 극복하는 핵심 최적화 알고리즘으로 적용된다.

## 출처
- Wang et al. (2021) "Understanding and Mitigating Gradient Flow Pathologies in Physics-Informed Neural Networks".
- Chen et al. (2018) "GradNorm: Gradient Normalization for Adaptive Loss Balancing in Deep Multitask Networks".
