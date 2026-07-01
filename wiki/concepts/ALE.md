---
type: concept
title: ALE
aliases: [Atomic Layer Etching, 원자층 식각, PEALE, 원자층 식각 공정]
domain: [semiconductor]
tags: [공정, 식각, 원자층, Sub-3nm]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[MOSFET]]"]
relates_to: ["[[ALD]]", "[[GAAFET]]", "[[HAR Etching]]"]
sources: ["[[Journal of Vacuum Science & Technology A]]", "[[Lam Research Technical Review]]"]
---
# ALE

> 표면 반응 및 탈착을 단계별로 분리하여 원자 한 층 단위로 재료를 선택적으로 조절 정밀 깎아내는 하이엔드 식각 공정.

ALE(Atomic Layer Etching, 원자층 식각)는 기판 표면의 표면 원자층을 원자 한 층(Single Atomic Layer) 단위로 미세 제어하여 깎아내는 자기제한적(Self-Limiting) 디지털 식각 기술이다. 고전적 RIE(반응성 이온 식각) 공정이 화학 가스와 활성화 이온 빔을 동시에 주입하여 고에너지 물리-화학적 충격으로 재료를 식각하는 방식이라면, ALE는 증착 분야의 [[ALD]] 공정과 마찬가지로 화학적 개질과 물리적 탈착을 시차를 두고 분리 실행한다.

표준 등방성/비등방성 ALE의 1 사이클은 다음과 같은 자기제한 4단계로 구성된다:
1. **표면 개질 가스 주입 (Modification Step)**: 식각할 최상위 원자층 표면에 화학 반응 가스($Cl_2, F_2$ 등)를 주입하여 표면층만 화학적으로 불안정한 변형층(Modified Layer)으로 흡착 변환시킴.
2. **제1 퍼지 (First Purge)**: 반응하지 않은 화학 가스를 퍼지하여 기상 상호 반응을 차단함.
3. **이온 탈착 조절 주입 (Removal Step)**: 저에너지 둔성 이온($Ar^+$ 등) 전하 빔이나 이온 노출을 인가하여, 하부의 변형되지 않은 안정적 정규 원자층에는 물리적 손상을 주지 않고 상부의 화학 변형층만 임계 에너지 탈착(Desorption)시킴.
4. **제2 퍼지 (Second Purge)**: 식각 부산물을 퍼지함.

ALE는 일반 RIE 공정에서 피할 수 없었던 식각 손상(Etch-Induced Damage), 미세 격자 왜곡, 래칫 결함을 근본적으로 방지할 수 있다. 무엇보다 특정 재료만 깎아내고 타 재료는 원자 한 층도 손상시키지 않는 **극상의 선택비(Selective Etch Ratio)**를 제공한다. 이 선택적 ALE 공정은 [[GAAFET]] 공정에서 Si/SiGe 이종 슈퍼라티스 적층 층 중 SiGe만 선택적으로 녹여내는 나노시트 방출(Nanosheet Release) 공정과, [[3D NAND]] 미세 채널 홀 형성 시 핵심 패턴 가이드로 광범위하게 활용된다.

## 관계
- 원자층 증착 기술인 [[ALD]]와 대칭을 이루는 원자층 미세 식각 공정이다.
- [[GAAFET]] 제조 시 Si 나노시트에 손상을 주지 않고 SiGe 층만 선택 제거하는 핵심 공정 솔루션이다.
- 식각 선택비 및 플라즈마 제어 한계를 극복하여 미세 패턴의 원자 수준 수율을 보장한다.

## 출처
- [[Journal of Vacuum Science & Technology A]]
- [[Lam Research Technical Review]]
