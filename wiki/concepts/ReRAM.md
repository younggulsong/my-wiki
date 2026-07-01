---
type: concept
title: ReRAM
aliases: [Resistive RAM, 저항변화 메모리, RRAM, 멤리스터, Memristor]
domain: [semiconductor]
tags: [메모리, NVM, 차세대메모리, 뉴로모픽, PIM]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[MOSFET]]"]
relates_to: ["[[STT-MRAM]]", "[[FeFET]]", "[[3D NAND]]"]
sources: ["[[Nature Nanotechnology]]", "[[IEEE International Electron Devices Meeting]]"]
---
# ReRAM

> 금속 산화물 박막 내 산소 공공 또는 전도성 필라멘트의 생성과 소멸을 통해 저항 상태를 가변 전환하는 차세대 메모리.

ReRAM(Resistive Random-Access Memory, 저항변화 메모리 / 멤리스터 Memristor)은 절연성 금속 산화물(Metal Oxide, 예: $HfO_x, TaO_x, TiO_x$) 박막 양단에 전기적 바이어스를 인가하여 소재 내부의 전기적 저항 상태를 고저항 상태(HRS, Off)와 저저항 상태(LRS, On)로 비휘발성 반전 전환시키는 차세대 저항 메모리다.

ReRAM의 저항 전환 물리 메커니즘은 크게 두 가지로 분류된다:
1. **산소 공공 필라멘트형 (Oxide ReRAM)**: 강한 전기장이 인가되면 산화물 박막 내부의 산소 이온($O^{2-}$)이 이탈하여 양전하를 띤 산소 공공(Oxygen Vacancy)이 전극 방향으로 사슬처럼 연결되어 전도성 미세 필라멘트(Conductive Filament)를 형성함.
2. **전도성 이온 필라멘트형 (CBRAM, Conductive-Bridging RAM)**: 활성 금속 전극(Ag, Cu)에서 이온화된 금속 이온이 산화막을 침투하여 금속성 브릿지 필라멘트를 물리적으로 생성함.

ReRAM은 단순한 상/하부 금속 전극 사이에 산화막을 끼워 넣은 교차점(Cross-point) 2단자 구조를 가질 수 있어 셀 구조가 지극히 단순하며, 4nm 이하의 극미세 스케일링과 3차원 크로스포인트 적층에 지극히 유리하다. 무엇보다 필라멘트의 굵기를 아날로그(Analog) 단위로 미세 제어할 수 있어 비트 0과 1의 이분법을 넘어 연속적인 아날로그 콘덕턴스(Conductance) 상태를 가질 수 있다.

이 아날로그 가변 저항 특성은 인공지능 시냅스(Synapse) 가중치를 직접 물리적으로 체현할 수 있어, 메모리 내부에서 직접 행렬-벡터 곱셈(GEMM) 연산을 수행하는 **뉴로모픽 컴퓨팅(Neuromorphic Computing) 및 PIM(Processing-In-Memory)** 분야의 아키텍처 핵심 반도체 소자로 주목받고 있다.

## 관계
- 스핀 기반인 [[STT-MRAM]] 및 강유전체 기반인 [[FeFET]]과 경쟁하는 대표적인 2단자 비휘발성 차세대 메모리다.
- 아날로그 콘덕턴스 상태 제어를 통해 PIM 및 뉴로모픽 인공지능 가속기 소자로 확장 적용된다.

## 출처
- [[Nature Nanotechnology]]
- [[IEEE International Electron Devices Meeting]]
