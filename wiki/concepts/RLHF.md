---
type: concept
title: RLHF
aliases: [Reinforcement Learning from Human Feedback, 인간 피드백 강화학습, InstructGPT, DPO, Direct Preference Optimization, 선호 정렬, Constitutional AI]
domain: [ai]
tags: [딥러닝, 강화학습, 정렬, LLM]
origin: background
created: 2026-06-27
updated: 2026-06-28
builds_on: ["[[Fine-tuning]]"]
relates_to: ["[[GPT]]", "[[Hallucination]]", "[[PPO]]", "[[GRPO]]"]
sources: []
---
# RLHF

> **Reinforcement Learning from Human Feedback**(인간 피드백 기반 강화학습)의 약어로, 인간 선호 데이터로 보상 모델을 학습하고, 이를 신호로 LLM을 강화학습으로 정렬하는 기법.

## 동기

[[GPT]] 같은 사전학습 모델은 "다음 토큰을 예측"하도록 훈련됐다 — "도움이 되고, 해롭지 않고, 정직하게" 응답하도록 훈련된 것이 아니다. 이 불일치(misalignment)를 해소하는 것이 RLHF의 목표다.

## 3단계 파이프라인

**1단계 — SFT (Supervised Fine-Tuning)**

전문가가 작성한 (프롬프트, 응답) 시연 데이터로 [[Fine-tuning]]한다. 모델이 지시에 응하는 기본 능력을 획득한다.

**2단계 — 보상 모델 (Reward Model) 학습**

동일 프롬프트에 대한 두 응답 $(y_1, y_2)$를 인간 평가자가 비교해 선호 데이터 $\{(x, y_w, y_l)\}$를 구축한다($y_w$가 선호됨, $y_l$이 비선호). 이를 Bradley-Terry 모델로 학습한다:

$$\mathcal{L}_{\text{RM}} = -\mathbb{E}_{(x, y_w, y_l)}\!\left[\log \sigma\!\left(r_\phi(x, y_w) - r_\phi(x, y_l)\right)\right]$$

**3단계 — [[PPO]]로 정책 최적화**

보상 모델 $r_\phi$를 환경으로 삼아 [[PPO]] 알고리즘으로 LLM 정책 $\pi_\theta$를 최적화한다. 보상을 높이되 SFT 모델에서 너무 멀어지지 않도록 KL 페널티를 추가한다:

$$\mathcal{L}_{\text{RLHF}} = \mathbb{E}_{x \sim \mathcal{D},\, y \sim \pi_\theta}\!\left[r_\phi(x, y) - \beta \cdot \text{KL}\bigl[\pi_\theta(y \mid x) \,\|\, \pi_{\text{SFT}}(y \mid x)\bigr]\right]$$

KL 계수 $\beta$는 "정렬 강도"를 조절한다 — $\beta$가 크면 SFT 모델에 가깝게, 작으면 보상을 더 공격적으로 최대화한다.

## DPO (Direct Preference Optimization)

보상 모델 없이 선호 쌍으로 직접 정책을 최적화한다:

$$\mathcal{L}_{\text{DPO}} = -\mathbb{E}\!\left[\log \sigma\!\left(\beta \log \frac{\pi_\theta(y_w|x)}{\pi_{\text{ref}}(y_w|x)} - \beta \log \frac{\pi_\theta(y_l|x)}{\pi_{\text{ref}}(y_l|x)}\right)\right]$$

PPO의 복잡한 파이프라인(보상 모델 훈련, RL 루프)을 없애고 단순한 분류 손실로 동등한 정렬 효과를 낸다. 오픈소스 진영(Llama, Mistral 등)에서 RLHF 대신 널리 채택된다.

## 보상 해킹 (Reward Hacking)

RLHF의 구조적 위험: 보상 모델은 인간 선호의 **근사**일 뿐이다. 정책이 보상 모델의 허점을 발견해 인간이 실제로 원하지 않지만 높은 점수를 받는 응답을 생성하는 현상이 발생한다. 예: 불필요하게 길고 자신 있는 응답, 겉으로만 도움이 되는 척하는 응답. 이것이 [[Hallucination]]과 연결되기도 한다 — 모델이 "그럴듯하게 들리는 틀린 대답"을 보상받을 수 있다.

**Constitutional AI (Anthropic)**: 보상 모델 대신 원칙 목록(constitution)을 LLM 자신에게 주어 비평·수정하게 하는 방식으로 보상 해킹을 완화한다.

## 관계
- [[Fine-tuning]]의 SFT 단계 위에 선호 정렬을 추가하는 것이 RLHF의 구조다.
- [[Hallucination]]은 RLHF가 완화하고자 하는 목표지만, 보상 해킹으로 오히려 악화될 위험도 있다.
- [[GRPO]]는 가치 네트워크를 없애고 샘플 그룹의 상대적 보상을 활용하는 최신 경량 강화학습 정렬 알고리즘이다.

## 출처
- Ouyang et al. (2022) "Training language models to follow instructions with human feedback" — InstructGPT.
- Rafailov et al. (2023) "Direct Preference Optimization: Your Language Model is Secretly a Reward Model".
- Bai et al. (2022) "Constitutional AI: Harmlessness from AI Feedback" — Anthropic.
