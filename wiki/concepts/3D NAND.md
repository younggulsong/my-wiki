---
type: concept
title: 3D NAND
aliases: [3D NAND Flash, V-NAND, 수직적층 플래시, 3D 낸드 플래시]
domain: [semiconductor]
tags: [메모리, NAND, 비휘발성메모리, 3D집적]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[MOSFET]]"]
relates_to: ["[[3D DRAM]]", "[[HAR Etching]]", "[[ALD]]"]
sources: ["[[Samsung V-NAND Technical Paper]]", "[[IEEE International Electron Devices Meeting]]"]
---
# 3D NAND

> 평면 셀을 수직 방향으로 높게 쌓아 올리고 3차원 원통형 게이트(BiCS/게이트올어라운드) 구조를 형성하여 초고밀도를 구현하는 비휘발성 플래시 메모리.

3D NAND(3D 낸드 플래시, 삼성전자 상표명 V-NAND)는 2013년 삼성전자가 세계 최초로 상용화한 3차원 수직 적층 비휘발성 메모리다. 기존 2D 평면 낸드 플래시는 15nm 이하 노드에 도달하면서 인접한 플로팅 게이트(Floating Gate) 간에 전자 전하 간섭 현상(Crosstalk)이 극심해지고, 셀 셀 크기가 너무 줄어들어 전자를 저장할 전하 셀 체적이 한계에 부딪혔다.

3D NAND는 이 2D 한계를 평면 수평 미세화 대신 **수직 다층 적층(Vertical Stacking)**으로 전환하여 근본 해결했다. 기존 planar의 플로팅 게이트 대신, 절연체인 부동 질화막($Si_3N_4$)에 전자를 트랩하여 기억하는 **CTF(Charge Trap Flash)** 기술을 채택하고, 그 중 3차원 원통형 채널 수직 홀을 뚫어 게이트가 원형으로 둘러싸는 Charge Trap 전하 저장 아키텍처를 적용했다.

3D NAND 양산의 적층 레이어 경쟁(128단 → 236단 → 300단+ → 400단+)은 반도체 제조 공정 기술의 정점을 보여준다:
1. **[[HAR Etching|고종횡비 식각 (HAR Etching)]]**: 수십~수백 층으로 쌓인 산화막/질화막(ONON) 몰드 층을 단 한 두 번의 에칭으로 원형 관통하는 식각 공정. 깊이가 깊어짐에 따라 한번에 관통하지 않고 두 번 나누어 구멍을 뚫어 연결하는 싱글/더블 스택(Double-Stacking) 기술이 쓰인다.
2. **COP / CuA (Cell-on-Peri / Circuit-under-Array)**: 셀 트랜지스터 어레이 하부에 로직 주변 회로(Peri)를 먼저 배치하여 웨이퍼 풋프린트를 극대화하는 아키텍처.
3. **웨이퍼 본딩 3D NAND**: 셀 웨이퍼와 페리 웨이퍼를 각각 만든 후 두 웨이퍼를 [[Hybrid Bonding|하이브리드 본딩]]으로 다이렉트 접합하는 차세대 고수율 공정이 정착되고 있다.

## 관계
- 수평 스케일링 데드엔드에 부딪힌 2D 플래시 메모리를 수직 공간으로 재구축한 비휘발성 메모리 대명사다.
- 300단 이상 수직 관통 홀 형성을 위해 [[HAR Etching]] 공정과 셀 유전체 도포를 위한 [[ALD]] 공정을 사활적으로 이용한다.

## 출처
- [[Samsung V-NAND Technical Paper]]
- [[IEEE International Electron Devices Meeting]]
