---
type: concept
title: GPT
aliases: [Generative Pretrained Transformer, 생성형 사전학습 트랜스포머, GPT-2, GPT-3, GPT-4, ChatGPT]
domain: [ai]
tags: [딥러닝, 언어모델, Transformer, 생성모델]
origin: background
created: 2026-06-27
updated: 2026-06-27
builds_on: ["[[Transformer]]", "[[Self-Supervised Learning]]"]
relates_to: ["[[BERT]]", "[[RLHF]]", "[[Scaling Laws]]", "[[In-Context Learning]]", "[[KV Cache]]"]
sources: []
---
# GPT

> **Generative Pre-trained Transformer**의 약어로, [[Transformer]] 디코더만으로 구성된 자기회귀 언어 모델 계열 — 다음 토큰 예측 목적함수로 대규모 텍스트에 사전학습된다.

## 학습 목적함수

GPT의 사전학습 목표는 다음 토큰의 로그 가능도를 최대화하는 것이다:

$$\mathcal{L} = -\sum_{t=1}^{T} \log P(x_t \mid x_1, x_2, \ldots, x_{t-1};\; \theta)$$

이 단일 목적함수는 단순하지만, 수천억 토큰 규모에서 학습하면 번역·요약·코드·추론 등 다양한 능력이 창발(emerge)한다. [[Self-Supervised Learning]]의 대표 사례로, 레이블 없이 텍스트 자체가 무한한 (입력, 정답) 쌍을 제공한다.

## 인과적 마스킹 (Causal Masking)

디코더의 Self-Attention은 미래 토큰을 볼 수 없도록 어텐션 맵의 상삼각 부분을 $-\infty$로 마스킹한다(Softmax 후 0이 됨). 덕분에 훈련과 추론이 일관성을 유지한다 — 훈련 때와 추론 때 모두 이전 토큰만 조건으로 삼는다. [[BERT]]와의 근본적 차이이기도 하다.

## 생성 시 샘플링

학습된 모델은 매 스텝마다 어휘집 전체에 대한 확률 분포 $P(x_t \mid x_{<t})$를 출력한다. 여기서 다음 토큰을 고르는 방법:

- **Greedy**: 매 스텝 최대 확률 토큰 선택. 빠르지만 단조롭다.
- **Temperature**: 로짓을 $T$로 나눠 분포를 조절. $T < 1$이면 더 결정론적, $T > 1$이면 더 다양하다.
- **Top-k**: 상위 $k$개 토큰 중에서만 샘플링.
- **Top-p (nucleus)**: 누적 확률 $p$ 이내의 최소 토큰 집합에서 샘플링.

실제 서비스에선 보통 temperature + top-p를 조합한다.

## 규모별 계보

| 모델 | 파라미터 | 출시 | 핵심 |
|------|---------|------|------|
| GPT-1 | 117M | 2018 | 사전학습+파인튜닝 패러다임 제시 |
| GPT-2 | 1.5B | 2019 | Zero-shot 생성 능력 관찰 |
| GPT-3 | 175B | 2020 | [[In-Context Learning]] 창발 |
| InstructGPT | 175B | 2022 | [[RLHF]]로 지시 따르기 정렬 |
| GPT-4 | 미공개 | 2023 | 멀티모달, MoE 추정 |

## 관계
- [[BERT]]는 인코더만 쓰고 양방향 MLM으로 훈련된 대조적 설계다 — GPT는 생성, BERT는 이해에 강하다.
- [[Scaling Laws]]는 GPT 계열 확장 전략의 이론적 토대다.
- [[RLHF]]는 사전학습된 GPT를 사람의 선호에 맞게 정렬하는 후처리 단계다.
- [[KV Cache]]는 GPT의 자기회귀 추론에서 필수 최적화다.

## 출처
- Radford et al. (2018) "Improving Language Understanding by Generative Pre-Training" — GPT-1.
- Radford et al. (2019) "Language Models are Unsupervised Multitask Learners" — GPT-2.
- Brown et al. (2020) "Language Models are Few-Shot Learners" — GPT-3.
