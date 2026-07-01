---
type: concept
title: Fine-tuning
aliases: [파인튜닝, 미세조정, 파인-튜닝, SFT, Supervised Fine-Tuning, PEFT, LoRA, QLoRA, 전이학습]
domain: [ai]
tags: [딥러닝, 전이학습, 학습 패러다임]
origin: background
created: 2026-06-27
updated: 2026-06-27
builds_on: ["[[Self-Supervised Learning]]"]
relates_to: ["[[RLHF]]", "[[GPT]]", "[[BERT]]", "[[RAG]]"]
sources: []
---
# Fine-tuning

> 대규모 사전학습(pretraining)으로 얻은 모델을 특정 과제나 도메인의 소량 데이터로 추가 학습해 적응시키는 방법.

## 전제: 전이학습의 논리

사전학습된 모델([[GPT]]·[[BERT]])은 수천억 토큰을 통해 언어의 범용 구조(문법·의미·세계 지식)를 이미 내재화했다. Fine-tuning은 이 기반 위에서 **소량의 과제별 데이터**로 파라미터를 조정한다. 처음부터 학습하면 필요한 데이터의 100분의 1에서 1000분의 1로 동등하거나 더 나은 성능을 낸다.

## 전체 파라미터 Fine-tuning (Full Fine-tuning)

모든 가중치 $\theta$를 갱신한다. 목표는 과제 손실 $\mathcal{L}_{\text{task}}$를 최소화하는 것:

$$\theta^* = \arg\min_\theta \mathcal{L}_{\text{task}}(\theta)$$

가장 강력하지만, 사전학습 모델과 같은 크기의 완전한 복사본이 과제마다 저장돼야 한다. 파라미터 수가 클수록 메모리·스토리지 비용이 폭발적으로 커진다. **재앙적 망각(catastrophic forgetting)**: 새 과제를 학습할 때 이전 능력이 크게 저하될 수 있다.

## LoRA (Low-Rank Adaptation)

전체 파라미터를 갱신하는 대신, 각 가중치 행렬 $W \in \mathbb{R}^{d \times k}$의 변화량 $\Delta W$를 두 저랭크 행렬의 곱으로 근사한다:

$$W' = W + \Delta W = W + B A, \quad B \in \mathbb{R}^{d \times r},\; A \in \mathbb{R}^{r \times k},\; r \ll \min(d, k)$$

원본 $W$는 동결(freeze)하고 $B$와 $A$만 학습한다. 랭크 $r$을 작게 유지하면(예: $r = 8, 16$) 학습 파라미터 수가 전체의 0.1~1% 수준으로 줄어든다. 추론 시에는 $W + BA$를 미리 병합하면 지연(latency) 증가가 없다.

**QLoRA**: 기본 모델을 4비트로 양자화한 상태에서 LoRA를 적용한다. 70B 모델을 단일 48GB GPU로 파인튜닝할 수 있을 만큼 메모리를 절감한다.

## SFT → RLHF 파이프라인

현대 LLM 정렬 파이프라인:

1. **SFT (Supervised Fine-Tuning)**: 전문가 작성 지시-응답 쌍으로 기본 지시 따르기를 학습.
2. **[[RLHF]]**: 선호 피드백으로 가치 정렬(유익하고, 해롭지 않고, 정직하게).

SFT 없이 바로 RLHF를 하면 불안정하다 — SFT는 RLHF의 출발점을 만들어주는 역할이다.

## RAG vs Fine-tuning

| | Fine-tuning | [[RAG]] |
|--|--|--|
| 지식 갱신 | 재학습 필요 | 문서 추가만 | 
| 행동 양식 변경 | 강력 | 약함 |
| 추론 비용 | 기본 모델과 동일 | 검색 오버헤드 |
| 적합 용도 | 어조·형식·도메인 언어 | 실시간 지식·출처 인용 |

실용적으로는 둘을 결합(Fine-tuning + RAG)하는 경우도 많다.

## 관계
- [[RLHF]]는 Fine-tuning의 한 변형으로, 사람 선호를 보상 신호로 삼아 정렬한다.
- [[Self-Supervised Learning]]으로 사전학습된 모델을 Fine-tuning하는 것이 현대 AI의 지배적 패러다임이다.

## 출처
- Howard & Ruder (2018) "Universal Language Model Fine-Tuning for Text Classification" — ULMFiT, NLP Fine-tuning 패러다임.
- Hu et al. (2022) "LoRA: Low-Rank Adaptation of Large Language Models".
- Dettmers et al. (2023) "QLoRA: Efficient Finetuning of Quantized LLMs".
