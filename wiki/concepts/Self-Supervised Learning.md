---
type: concept
title: Self-Supervised Learning
aliases: [자기지도학습, SSL, 자기지도 학습, 사전학습, Pretraining, 대조 학습, Contrastive Learning]
domain: [ai]
tags: [딥러닝, 학습 패러다임, 사전학습]
origin: background
created: 2026-06-27
updated: 2026-06-27
builds_on: []
relates_to: ["[[GPT]]", "[[BERT]]", "[[Fine-tuning]]", "[[Scaling Laws]]"]
sources: []
---
# Self-Supervised Learning

> 레이블 없는 데이터에서 데이터 자체를 감독 신호로 삼아 표현을 학습하는 패러다임.

## 핵심 아이디어

지도 학습(supervised learning)은 인간이 레이블을 달아야 한다 — 비용이 크고 규모를 늘리기 어렵다. Self-Supervised Learning은 **데이터 안에 이미 있는 구조**를 예측 과제(pretext task)로 바꿔, 레이블 없는 데이터를 무한한 감독 신호로 활용한다. 인터넷의 수조 토큰 텍스트와 수십억 이미지를 그대로 학습에 쓸 수 있다는 것이 현대 AI를 가능케 한 핵심이다.

## 언어: 생성형 목적함수

**Causal LM (CLM)** — [[GPT]] 방식:

$$\mathcal{L}_{\text{CLM}} = -\sum_{t=1}^{T} \log P(x_t \mid x_1, \ldots, x_{t-1};\; \theta)$$

텍스트는 자연적으로 순서가 있으므로, 수조 토큰 텍스트에서 자동으로 무한한 (컨텍스트, 다음 토큰) 쌍이 만들어진다.

**Masked LM (MLM)** — [[BERT]] 방식:

$$\mathcal{L}_{\text{MLM}} = -\sum_{i \in \mathcal{M}} \log P(x_i \mid x_{\backslash \mathcal{M}};\; \theta)$$

마스킹된 위치 집합 $\mathcal{M}$의 토큰을 양방향 문맥 $x_{\backslash \mathcal{M}}$으로 복원한다.

## 비전: 대조 학습 (Contrastive Learning)

이미지에는 CLM 같은 자연스러운 순서가 없다. 대신 **같은 이미지의 두 다른 증강(augmentation)은 유사해야 하고, 다른 이미지는 달라야 한다**는 가정으로 목적함수를 구성한다.

**InfoNCE 손실** (SimCLR, MoCo 등):

$$\mathcal{L}_{\text{InfoNCE}} = -\log \frac{\exp(\text{sim}(z_i, z_j) / \tau)}{\sum_{k=1}^{2N} \mathbf{1}_{[k \neq i]} \exp(\text{sim}(z_i, z_k) / \tau)}$$

여기서 $z_i, z_j$는 같은 이미지의 두 증강 표현, $\tau$는 온도(temperature) 파라미터, 분모는 배치 내 모든 다른 샘플이다. 이 손실은 양성 쌍(positive pair)은 가깝게, 음성 쌍(negative pair)은 멀게 밀어붙인다.

## DINO / MAE: 마스킹 기반 비전 SSL

**MAE** (Masked Autoencoders): 이미지 패치의 75%를 마스킹하고 복원하는 MLM의 비전 버전. **DINO**는 교사-학생 자기증류(self-distillation)로 레이블 없이 강력한 특징을 학습한다. Vision Transformer(ViT)와 결합해 세그멘테이션·물체 탐지에 우수한 제로샷 성능을 보인다.

## 사전학습 → 파인튜닝 패러다임

Self-Supervised Learning의 실용적 가치는 **범용 표현 → 전문화** 흐름에 있다. 방대한 무레이블 데이터로 얻은 표현은 다양한 하위 과제의 공통 출발점이 되고, 소량 레이블 데이터로 [[Fine-tuning]]하면 과제별 성능을 빠르게 획득한다. [[Scaling Laws]]는 이 사전학습의 규모 확장이 예측 가능하게 성능을 향상시킴을 보였다.

## 관계
- [[GPT]]와 [[BERT]]는 각각 CLM·MLM으로 구현된 대표 Self-Supervised Learning 언어 모델이다.
- [[Fine-tuning]]은 Self-Supervised Learning 사전학습의 필수 후속 단계다.
- [[Scaling Laws]]는 Self-Supervised Learning의 규모 확장이 성능 향상을 예측 가능하게 따른다는 것을 보였다.

## 출처
- Chen et al. (2020) "A Simple Framework for Contrastive Learning of Visual Representations" — SimCLR.
- He et al. (2022) "Masked Autoencoders Are Scalable Vision Learners" — MAE.
- Caron et al. (2021) "Emerging Properties in Self-Supervised Vision Transformers" — DINO.
- LeCun (2022) "A Path Towards Autonomous Machine Intelligence" — SSL을 미래 AI의 핵심으로 정리.
