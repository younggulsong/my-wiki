---
type: concept
title: Hybrid Bonding
aliases: [Direct Cu-Cu Bonding, 하이브리드 본딩, Wafer-to-Wafer Bonding, DBI]
domain: [semiconductor]
tags: [패키징, 공정, 3D집적, 첨단패키징]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[CoWoS]]", "[[Silicon Interposer]]"]
relates_to: ["[[HBM4]]", "[[CFET]]", "[[BSPDN]]", "[[UCIe]]"]
sources: ["[[ECTC (Electronic Components and Technology Conference)]]", "[[Sony CMOS Image Sensor Tech Paper]]"]
---
# Hybrid Bonding

> 솔더 범프 없이 유전체(Dielectric)와 구리(Cu) 콘택트를 분자 수준에서 직접 동시에 접합하여 극소 피치 수직 인터커넥트를 구현하는 3D 본딩 기술.

하이브리드 본딩(Hybrid Bonding, 기술 상표명 Direct Bond Interconnect, DBI)은 기존 칩 간 수직 적층에 사용되던 마이크로범프(Microbump)를 완전히 제거하고, 두 웨이퍼 또는 다이 표면의 절연막(유전체, 주로 $SiO_2$ 또는 $SiCN$)과 구리(Cu) 패드를 매개체 없이 직접 접합하는 초고밀도 3D 집적 기술이다. "하이브리드"라는 명칭은 절연체 대 절연체의 화학적 유전체 본딩과 구리 대 구리의 금속 원자 상호拡散(Interdiffusion) 본딩이 한 공정 내에서 동시에 이루어지는 데서 유래했다.

전통적인 마이크로범프 적층 방식은 범프의 물리적 물리적 높이와 리플로우(Reflow) 시 측면으로 찌그러지는 현상 때문에 피치(Pitch, 범프 간 중심 거리)를 10µm 이하로 줄이기 어렵고, 범프 간 간격을 메우기 위한 언더필(Underfill) 형성이 불가능해지는 기계적 한계에 부딪힌다. 반면 하이브리드 본딩은 표면이 극도로 평탄화된 상태에서 접합되므로 **1µm 이하의 울트라 파인 피치(Ultra-fine Pitch)** 접합이 가능하다. 이를 통해 단위 면적당 수직 인터커넥트 핀 밀도를 100배 이상 증가시킬 수 있으며, 범프 공백에 따른 RC 기생 전용 용량 및 전기적 저항을 대폭 낮추어 대역폭 증대 및 전력 효율성을 극대화한다.

하이브리드 본딩 공정은 Wafer-to-Wafer (W2W) 방식과 Die-to-Wafer (D2W) 방식으로 나뉜다. 수율이 검증된 KGD(Known Good Die)만을 선별하여 접합하는 D2W 방식이 난이도가 높으나 산업적 효용이 크다. 공정의 승패를 결정하는 기술적 핵심 요소는 **거친 표면 거칠기(Roughness < 0.5nm) 제어를 위한 미세 Chemical Mechanical Polishing (CMP)**와 **구리 리세스(Cu Recess) 정밀 제어**다. 상온 접합 시 유전체 표면이 먼저 수소 결합(Hydrogen Bonding)으로 밀착된 후, 약 300~400℃의 어닐링(Annealing) 열처리 과정을 거친다. 이 열처리 과정에서 구리가 유전체보다 열팽창 계수(CTE)가 높아 밖으로 부풀어 오르면서 갭 없이 치밀한 Cu-Cu 금속 원자 결정립(Grain Bound) 상호 결합을 형성한다. 구리 리세스가 너무 깊으면 공극(Void)이 발생하고, 반대로 구리가 돌출되면 유전체 접합을 방해하여 웨이퍼 전체 수율을 파괴한다.

## 관계
- [[HBM4]] 16단 및 20단 적층에서 패키지 높이 한계와 열저항 문제를 극복하는 핵심 패키징 솔루션이다.
- [[BSPDN]] 및 차세대 3D [[CFET]] 공정에서 전면 소자와 캐리어 웨이퍼/후면 기판 접합의 기본 기반 기술로 동작한다.
- 초고밀도 파인 피치 특성을 통해 [[UCIe]] 칩렛 프로토콜 표준과 결합하여 이종 로직 칩 간의 물리적 장벽을 허문다.

## 출처
- [[ECTC (Electronic Components and Technology Conference)]]
- [[Sony CMOS Image Sensor Tech Paper]]
