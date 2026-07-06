---
type: concept
title: Large Vision Model
aliases: [LVM, 대형 비전 모델]
domain: [ai]
tags: [컴퓨터비전, 시각지각, 생성형AI]
origin: commissioned
created: 2026-06-29
updated: 2026-06-29
builds_on: ["[[Vision Transformer]]", "[[Self-Supervised Learning]]"]
relates_to: ["[[Large AI Model]]", "[[Large Multimodal Model]]", "[[Diffusion Model]]"]
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# Large Vision Model

> 대규모 시각 데이터(이미지·비디오)를 처리하여 공간적 패턴 인식, 객체 탐지, 이미지 분할 및 생성을 전담하는 대형 인공지능 모델.

Large Vision Model(LVM)은 컴퓨터 비전 분야의 파운데이션 모델이다. 기존의 합성곱 신경망(CNN) 기반 소형 모델과 달리, 대규모 데이터셋과 [[Vision Transformer]](ViT) 또는 [[Diffusion Model]] 기반의 거대한 백본을 활용하여 시각적 지각 능력을 범용화했다.

SAM(Segment Anything Model), DINO 등 대표적인 LVM은 비지도/자가지도시각 학습([[Self-Supervised Learning]])을 통해 이미지 내 정밀한 객체 경계 추출 및 비디오 상의 시간적 흐름 이해에 뛰어난 성능을 보인다. 에이전트 환경에서는 주변 환경을 시각적으로 지각(Perception)하는 핵심 시각 인코더 역할을 담당한다.

## 관계
- [[Vision Transformer]]는 LVM이 대규모 시각 데이터를 병렬로 학습하고 지각하는 대표적인 백본 아키텍처다.
- [[Large Multimodal Model]]은 LVM의 시각 인코더와 [[Large Language Model]]의 텍스트 처리 능력을 연결하여 통합된 입출력을 제공한다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
