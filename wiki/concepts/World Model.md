---
type: concept
title: World Model
aliases: [세계 모델, 환경 모델, 내재적 환경 모델]
domain: [ai]
tags: [에이전트, 계획, 시뮬레이션, RL, 자율성]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Transformer]]", "[[Self-Supervised Learning]]", "[[RNN]]"]
relates_to: ["[[Agentic AI]]", "[[Multi-Agent System]]", "[[Large Reasoning Model]]", "[[ReAct]]"]
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# World Model

> 에이전트가 현실 환경과의 고비용·위험 상호작용 없이도, 내재된 인지 구조 안에서 미래 상태를 시뮬레이션하고 행동 결과를 예측하여 최적의 계획을 수립하게 돕는 내부 환경 아키텍처.

## 1. 정식 수식화와 4대 핵심 모듈

World Model은 관측 데이터 $x_t$, 행동 $a_t$, 은닉 상태 $s_t$ 사이의 정역학(Dynamics)을 확률적으로 모델링한다. Ha & Schmidhuber (2018) 및 Dreamer 프레임워크에 따른 표준 구조는 4가지 핵심 모듈로 구성된다:

1. **인지 표현 모델 (Perception / Vision Model, $V$)**: 고차원 시각·텍스트 관측 $x_t$를 저차원 잠재 표현 $z_t$로 압축한다.
   $$z_t \sim q_\phi(z_t \mid x_t)$$
2. **전이 동역학 모델 (Transition / Memory Model, $M$)**: 이전 잠재 상태 $h_{t-1}$, 잠재 표현 $z_{t-1}$, 그리고 실행한 행동 $a_{t-1}$을 기반으로 미래 상태 $h_t$를 예측한다 ([[RNN]]이나 [[Transformer]] 아키텍처 활용).
   $$h_t = f_\theta(h_{t-1}, z_{t-1}, a_{t-1})$$
3. **보상 및 예측 모델 (Reward & Discount Model, $R$)**: 시뮬레이션된 내재 상태 $h_t$로부터 기대 보상 $\hat{r}_t$ 및 에피소드 종료 여부를 예측한다.
   $$\hat{r}_t \sim p_\psi(r_t \mid h_t)$$
4. **제어/제안 모델 (Controller / Actor, $C$)**: 시뮬레이션된 잠재 공간 내부에서 보상을 최대화하는 최적 행동 $a_t$를 선택한다.
   $$a_t = C(h_t, z_t)$$

## 2. 상상 속에서의 자율 학습 (Dreaming / Internal Simulation)

World Model의 가장 큰 강점은 **"상상 속 학습(Learning in Imagination)"**이다. 에이전트는 실제 외부 환경과 물리적으로 상호작용하지 않고, 구축된 잠재 동역학 모델 $M$ 내부에서 수천 수만 단계의 궤적(Trajectory)을 시뮬레이션할 수 있다. 

이 방식은 다음과 같은 이점을 제공한다:
- **Sample Efficiency (샘플 효율성)**: 실제 환경 데이터가 극도로 부족한 임상, 로보틱스 환경에서 최소한의 경험으로 높은 성능 달성.
- **Safety (안전성)**: 자율주행이나 의료 에이전트가 위험한 행동(충돌, 부작용 처방)을 실제 환경에 적용하기 전에 내부적으로 미리 검증하고 차단.

## 3. Agentic AI 및 Reasoning Model에서의 역할

현대 거대 모델 기반 [[Agentic AI]]에서 World Model은 LLM/VLM의 단순 텍스트 생성 기능을 넘어 능동적 자율 에이전트로 진화하기 위한 핵심 구성요소다:
- **Planner의 가상 환경**: [[Large Reasoning Model]](o1, R1 등)이 Monte Carlo Tree Search(MCTS)나 추론 트리 검증을 수행할 때, 각 단계의 상태 변화와 결과를 시뮬레이션하는 기준점으로 작동한다.
- **다중 에이전트 동역학**: [[Multi-Agent System]]에서 에이전트는 타인의 행동 선택이 전체 환경에 미칠 영향을 World Model 내부에서 상호 예측하여 협력 또는 경쟁 전략을 수립한다.

## 관계
- [[Agentic AI]]의 3층 자율성 스택에서 의사결정과 계획을 담당하는 핵심 엔진이다.
- [[Large Reasoning Model]]의 다단계 추론 및 자기 검증(Self-Correction) 과정을 물리적/논리적으로 지지한다.
- [[ReAct]] 패턴의 Thought-Action-Observation 루프 중 Observation 단계를 내부 시뮬레이션으로 대체·보완한다.

## 출처
- Ha & Schmidhuber (2018) "Recurrent World Models Facilitate Policy Evolution".
- Hafner et al. (2023) "Mastering Diverse Domains through World Models" (DreamerV3).
- [[(2026) From Large AI Models to Agentic AI]] (Jiang et al., 2026).
