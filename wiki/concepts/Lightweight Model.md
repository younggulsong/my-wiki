---
type: concept
title: Lightweight Model
aliases: [경량화 AI 모델, Lightweight LAM, 경량화 모델]
domain: [ai]
tags: [경량화, 온디바이스, 에지컴퓨팅, 양자화]
origin: commissioned
created: 2026-06-29
updated: 2026-06-29
builds_on: ["[[Large AI Model]]"]
relates_to: ["[[Agentic AI]]"]
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# Lightweight Model

> 제한된 컴퓨팅 리소스, 낮은 메모리, 제한된 전력 환경(온디바이스·에지 단말 등)에서 실시간으로 효율적인 추론을 수행할 수 있도록 최적화된 경량화 AI 모델.

Lightweight Model(경량화 AI 모델)은 수십~수백억 개 파라미터를 가지는 거대 파운데이션 모델([[Large AI Model]])을 양자화(Quantization), 네트워크 가지치기(Pruning), 지식 증류(Knowledge Distillation) 기법 등을 적용해 연산량과 메모리 사용량을 절감한 모델이다.

6G 통신 기지국, 드론(UAV), 자율주행 차량, 스마트폰 등 지연 시간(Latency)이 극도로 중요한 에지 컴퓨팅 및 온디바이스 응용에서 핵심적인 구동 역할을 담당한다. 에이전틱 AI 아키텍처에서는 중앙의 거대 프론티어 모델을 거치지 않고 현장에서 즉각적이고 빠르게 분산 제어를 수행하는 에지 에이전트로 활용된다.

## 관계
- 거대 인공지능 모델([[Large AI Model]])의 파라미터와 연산 압축을 통해 유도된다.
- 실시간 환경 적응이 필요한 [[Agentic AI]] 시스템의 에지 노드 의사결정기로 쓰인다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
