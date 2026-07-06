---
type: concept
title: Vision Transformer
aliases: [ViT, 비전 트랜스포머]
domain: [ai]
tags: [비전, 아키텍처, 트랜스포머]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Transformer]]", "[[Positional Encoding]]", "[[Embedding]]"]
relates_to: ["[[Diffusion Model]]", "[[Multi-Head Attention]]"]
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# Vision Transformer

> **Vision Transformer**(ViT)는 이미지를 고정 크기 패치로 분할해 Transformer 인코더에 직접 입력함으로써, CNN 없이도 이미지 분류·인식에서 SOTA를 달성한 비전 모델 (Dosovitskiy et al., 2020).

ViT의 핵심 통찰은 "이미지도 시퀀스"라는 관점이다. 입력 이미지 $\mathbf{I}$를 $P \times P$ 픽셀의 패치로 나누고, 각 패치를 flatten해 선형 투영으로 임베딩한다. 여기에 분류 토큰 $z_\text{cls}$와 위치 인코딩 $\mathbf{E}_\text{pos}$를 더해 Transformer 인코더에 입력한다:

$$y = \text{Encoder}\!\left(\text{Concat}(z_\text{cls},\, \text{Flatten}(\text{Patch}(\mathbf{I}))) + \mathbf{E}_\text{pos}\right)$$

CNN이 국소적 특징(엣지·텍스처)을 귀납적으로 학습하는 것과 달리, ViT의 [[Multi-Head Attention]]은 **전역 의존성**을 첫 레이어부터 포착한다. 이 덕에 장거리 관계 모델링에 강하고 모델 규모 확장에 유리하다. 단, CNN이 가진 지역성·이동 불변성의 귀납적 편향이 없어서, 경쟁력 있는 성능을 내려면 대규모 데이터셋 사전학습이 필요하다.

ViT는 Large Vision Model(LVM)과 Large Multimodal Model(LMM)의 핵심 시각 인코더로 자리잡았다. SAM(Segment Anything Model), DINO 등 대표 LVM이 ViT를 백본으로 사용한다. [[Diffusion Model]]과 결합한 DiT(Diffusion Transformer) 구조로도 확장되어 고품질 이미지·비디오 생성에 쓰인다.

## 관계
- [[Transformer]] 구조를 시각 도메인에 직접 적용한 파생 아키텍처다.
- [[Positional Encoding]]으로 패치 위치 정보를 주입한다는 점에서 텍스트 Transformer와 동일한 원리다.
- [[Diffusion Model]]의 DiT 변형에서 U-Net을 대체하는 백본으로 쓰인다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
- Dosovitskiy et al. (2020) "An Image is Worth 16x16 Words" — ViT 원 논문.
