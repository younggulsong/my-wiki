---
type: concept
title: Scaling Laws
aliases: [스케일링 법칙, 신경망 스케일링 법칙, Chinchilla Laws, Chinchilla]
domain: [ai]
tags: [딥러닝, LLM, 경험 법칙]
origin: background
created: 2026-06-27
updated: 2026-06-27
builds_on: []
relates_to: ["[[GPT]]", "[[Self-Supervised Learning]]", "[[Mixture of Experts]]"]
sources: []
---
# Scaling Laws

> 신경망 성능(손실)이 파라미터 수 $N$, 데이터 토큰 수 $D$, 컴퓨팅 $C$의 멱함수(power law)로 예측 가능하게 향상된다는 경험 법칙.

## Kaplan 법칙 (2020)

Kaplan et al.은 언어 모델 손실이 각 변수의 멱함수를 따름을 보였다:

$$L(N) \propto N^{-\alpha_N}, \qquad L(D) \propto D^{-\alpha_D}, \qquad L(C) \propto C^{-\alpha_C}$$

로그-로그 스케일에서 직선이 나온다. 이것은 단순히 "더 크면 나아진다"가 아니라 **예측 가능한 수익률 곡선**이다 — 주어진 컴퓨팅 예산 $C$에서 어떤 $N$, $D$ 조합이 최적인지 미리 계산할 수 있다. Kaplan의 원래 결론은 "고정 컴퓨팅에서 $N$을 키우는 것이 $D$를 키우는 것보다 효과적"이었다.

## Chinchilla 법칙 (2022)

Hoffmann et al. (DeepMind)은 Kaplan이 $N$을 과대평가하고 $D$를 과소평가했음을 지적했다. 더 많은 모델 크기와 데이터 조합을 실험한 결과, **계산 효율 최적점은 $N$과 $D$를 동일 비율로 늘릴 때** 나타난다:

$$N_{\text{opt}} \approx \frac{C}{6D_{\text{opt}}}, \qquad D_{\text{opt}} \approx 20 \cdot N_{\text{opt}}$$

즉 파라미터 1개당 약 **20 토큰**이 최적이다. GPT-3(175B 파라미터, 300B 토큰)은 이 기준으로 과소학습 상태였다. Chinchilla(70B 파라미터, 1.4T 토큰)는 동일 컴퓨팅으로 GPT-3를 능가했다.

이 발견 이후 LLaMA 1·2·3, Mistral, Gemma 등 오픈소스 모델들은 모두 "compute-optimal보다 데이터를 더 쓰는" 전략을 채택한다 — 추론 비용을 낮추기 위해 더 작은 모델을 더 오래 학습하는 것이 실용적이기 때문이다.

## 창발(Emergence)과의 관계

Scaling Laws는 **언어 모델 손실**에 관한 법칙이다. 그러나 사람이 관심 갖는 하위 과제 성능(MMLU·코딩·수학)은 멱함수보다 갑자기 도약하는 **창발** 패턴을 보이기도 한다. Wei et al. (2022)은 특정 스케일 임계값에서 능력이 급격히 나타난다고 보고했다. 반론도 있다 — Schaeffer et al. (2023)은 비선형 평가 지표(exact match 등)가 창발처럼 보이게 만들 뿐, 선형 지표로 보면 점진적임을 보였다.

## 실용적 의미

소규모 실험으로 대규모 실험 성능을 예측해 **컴퓨팅 예산을 계획**할 수 있다. "이 아키텍처·데이터로 10배 더 학습하면 손실이 얼마나 떨어지는가"를 수식으로 추정한다.

## 관계
- [[GPT]] 계열의 규모 확장 전략이 Scaling Laws를 경험적 토대로 삼는다.
- [[Mixture of Experts]]는 동일 추론 컴퓨팅에서 더 많은 파라미터를 쓸 수 있어 $N$을 늘리는 효과를 낸다.

## 출처
- Kaplan et al. (2020) "Scaling Laws for Neural Language Models" — OpenAI.
- Hoffmann et al. (2022) "Training Compute-Optimal Large Language Models" — Chinchilla, DeepMind.
- Wei et al. (2022) "Emergent Abilities of Large Language Models".
- Schaeffer et al. (2023) "Are Emergent Abilities of Large Language Models a Mirage?".
