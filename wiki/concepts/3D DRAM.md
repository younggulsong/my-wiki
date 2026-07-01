---
type: concept
title: 3D DRAM
aliases: [3D DRAM, 3차원 디램, VCT DRAM, 4F2 DRAM, 수직 채널 트랜지스터 디램]
domain: [semiconductor]
tags: [메모리, DRAM, 3D집적, Sub-10nm]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[DRAM]]", "[[MOSFET]]"]
relates_to: ["[[3D NAND]]", "[[HAR Etching]]", "[[ALD]]", "[[HBM4]]"]
sources: ["[[IEEE International Electron Devices Meeting (IEDM)]]", "[[TechInsights Memory Report]]"]
---
# 3D DRAM

> 셀 트랜지스터 채널을 수직으로 세우거나 3차원으로 적층하여 Sub-10nm 풋프린트 한계를 물리적으로 돌파하는 차세대 DRAM 아키텍처.

3D DRAM(3차원 디램)은 지난 60년간 2차원 평면 기판 위에 형성되던 1T1C DRAM 셀 레이아웃을 3차원 수직 공간으로 전환하는 파격적 메모리 아키텍처다. 기존 평면 2D DRAM은 셀 면적이 $6F^2$에서 $4F^2$로 수평 축소되는 과정에서 셀 간 전기적 간섭(Crosstalk), 비트라인 기생 용량 급증, 그리고 25fF 이상의 캐패시터 용량을 담아내기 위한 식각 기계적 한계로 인해 10nm 이하 수평 스케일링이 지극히 불투명해졌다.

3D DRAM 구현을 위해 산업계가 집중 개발 중인 아키텍처는 크게 두 가지 방향이다:
1. **수직 채널 트랜지스터 (VCT, Vertical Channel Transistor)**: 평면상에 누워있던 셀 트랜지스터의 채널을 수직(Vertical) 방향으로 수직 기둥처럼 세우고, 게이트가 그 수직 기둥 측면을 완전히 감싸게 하는 구조. 트랜지스터가 차지하는 수평 면적을 최소화하여 $4F^2$ 셀 풋프린트를 구현하고, 정전기적 게이트 통제력을 극대화한다.
2. **수직 적층형 3D DRAM (Stackable 3D DRAM / 3D Monolithic DRAM)**: [[3D NAND]] 공정과 유사하게 셀 트랜지스터와 캐패시터(또는 1T-Capacitorless 소자)를 수직 축 방향으로 복수의 층(Layer)으로 다층 적층하는 구조다.

3D DRAM 공정의 핵심 현업 엔지니어링 챌린지는 수직 채널의 단질(Crystal Quality) 확보와 고종횡비 수직 패턴화다. 평면 실리콘 에피텍시와 달리 수직으로 형성되는 채널에는 폴리실리콘(Polysilicon)이나 IGZO(Indium Gallium Zinc Oxide) 같은 산화물 반도체(Oxide Semiconductor) 소재가 채용되는데, 이때 전하 이동도를 높이고 문턱 전압 균일성을 확보하는 원자층 증착([[ALD]]) 공정 제어가 필수적이다. 또한 셀을 수직으로 높게 관통하는 미세 수직 통로 형성을 위해 극한의 [[HAR Etching|고종횡비 식각]] 및 에칭 기술이 병행 도입된다.

## 관계
- 수평 스케일링이 물리적 한계에 부딪힌 기존 2D [[DRAM]]을 대체할 차세대 규격이다.
- 적층 및 채널 굴착 과정에서 [[3D NAND]]의 제조 패러다임과 [[HAR Etching]] 기술을 공유한다.

## 출처
- [[IEEE International Electron Devices Meeting (IEDM)]]
- [[TechInsights Memory Report]]
