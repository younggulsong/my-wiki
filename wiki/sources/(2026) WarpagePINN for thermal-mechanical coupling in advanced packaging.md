---
type: source
title: "(2026) WarpagePINN for thermal-mechanical coupling in advanced packaging"
source_type: paper
authors: [Chen et al.]
year: 2026
journal: "arXiv"
citations: 5
source_ref: raw/papers/warpagepinn-for-thermal-mechanical-coupling-in-advanced-packaging.pdf
url: https://arxiv.org/abs/2604.09633
domain: [ai, semiconductor, physics]
tags: [PINN, 다중물리, 첨단패키징, 칩렛]
created: 2026-07-05
updated: 2026-07-05
concepts: ["[[AI Co-Physics]]"]
---
# WarpagePINN for thermal-mechanical coupling in advanced packaging

> Chen et al. (2026). 칩렛 기반 첨단 패키징 구조의 열-기계적 변형(Thermal-mechanical warpage)을 예측하기 위해 PINN 프레임워크를 수립하고 해석 속도를 극대화한 실증 연구.

## 핵심 내용 (간략 요약)

### 문제
초고밀도 칩렛 패키징에서는 핫스팟에 따른 열 응력 변형(Warpage) 해석이 소자 파괴 예방의 핵심이나, 이종 기판 간의 복잡한 CAD 구조로 인해 전통 FEM 기반 수치해석 시뮬레이션의 계산 복잡도가 극단적으로 증가하여 실시간 예측이 불가했다.

### 방법
물리학적 평형 방정식(Equilibrium equations)과 경계 조건을 심층 신경망의 손실 함수에 다중 목적 패널티로 결합한 **WarpagePINN** 프레임워크를 제안하고, 푸리에 급수 형태의 좌표 엠베딩을 도입해 물리적 급경사 변형을 포착하도록 설계했다.

### 결론
유한요소법(FEM) 시뮬레이션 대비 정확도를 98% 이상 보존하면서 해석 연산 시간을 수십 분에서 실시간(수 밀리초) 수준으로 단축하여 하드웨어-소프트웨어 열 제어 공동 최적화를 실현했다.

### 시사점
반도체 물리 해석에 PINN을 결합해 실시간 모니터링 및 실시간 제어 설계 루프를 가능하게 만들었다.

## 세부 내용 (상세 기술)

### 지배 방정식 (Governing Equations)
WarpagePINN은 칩렛 패키징의 다중 물리 거동을 모델링하기 위해 두 가지 핵심 편미분 방정식(PDE)을 손실 함수에 임베딩한다.

1. **정상 상태 열전도 방정식 (Steady-State Heat Conduction)**:
   $$\nabla \cdot (k \nabla T) + Q = 0$$
   여기서 $T$는 온도 분포, $k$는 기판 및 칩의 열전도도 텐서, $Q$는 실리콘 칩렛의 동적 전력 소모로 인한 국소 열원(Heat Source)이다.

2. **기계적 평형 방정식 (Mechanical Equilibrium)**:
   $$\nabla \cdot \sigma + \mathbf{f} = 0$$
   여기서 $\sigma$는 코시 응력 텐서(Cauchy Stress Tensor), $\mathbf{f}$는 체적력(Body Force, 중력 등)이다.

3. **열팽창 및 구성 방정식 (Thermal Expansion & Constitutive Equation)**:
   열변형률(Thermal Strain) $\epsilon_{th}$와 총 변형률 $\epsilon$ 간의 관계식은 다음과 같이 기술된다:
   $$\epsilon_{th} = \alpha(T - T_0)\mathbf{I}$$
   $$\sigma = \mathbf{C} : (\epsilon - \epsilon_{th})$$
   여기서 $\alpha$는 열팽창 계수(CTE), $T_0$는 변형이 없는 기준 온도, $\mathbf{I}$는 2계 단위 텐서, $\mathbf{C}$는 재료의 4계 탄성 텐서(Stiffness Tensor)다.

### PINN 손실 함수 구성 (Loss Function Formulation)
네트워크의 총 손실 함수 $L_{total}$은 지배 방정식의 잔차(Residual)와 경계 조건을 강제하기 위해 다음과 같이 다중 목적으로 최적화된다:
$$L_{total} = w_{temp} L_{temp\_pde} + w_{mech} L_{mech\_pde} + w_{bc} L_{bc} + w_{data} L_{data}$$

- **$L_{temp\_pde}$**: 열전도 PDE 잔차의 평균 제곱 오차(MSE).
- **$L_{mech\_pde}$**: 기계적 평형 PDE 잔차의 MSE.
- **$L_{bc}$**: 기판 바닥면 고정 경계(Dirichlet) 및 표면 자유 경계(Neumann) 조건의 MSE.
- **$L_{data}$**: 소량의 센서 측정 온도 및 실제 Warpage 실측 데이터 피팅 오차.
- **$w$**: 각 오차 항목의 스케일을 조절하는 적응형 가중치 파라미터.

### 수치해석적 최적화 및 엠베딩 기법
1. **Fourier Feature Embedding**:
   입력 공간 좌표 $\mathbf{x} = (x, y, z)$를 고주파 사인·코사인 투영 행렬을 통해 엠베딩하여, 신경망이 칩과 범프 경계면 등에서 나타나는 급격한 응력 경계 구배(High-frequency gradient)를 원활하게 학습하도록 유도한다.
2. **Adaptive Residual Spatial Sampling**:
   물리적 잔차(PDE residual) 오차가 크게 나타나는 특정 기하학적 접합부(Interface) 영역에 동적으로 배치 포인트를 더 많이 샘플링하여 학습 수렴 속도를 높인다.

## 갱신한 개념
- [[AI Co-Physics]] (신규)
