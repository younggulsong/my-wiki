---
type: concept
title: STT-MRAM
aliases: [Spin-Transfer Torque MRAM, 스핀전달토크 자기메모리, MTJ MRAM]
domain: [semiconductor]
tags: [메모리, NVM, 차세대메모리, 스핀트로닉스, eNVM]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[MOSFET]]"]
relates_to: ["[[FeFET]]", "[[ReRAM]]", "[[SRAM]]"]
sources: ["[[IEEE Transactions on Magnetics]]", "[[Nature Materials]]"]
---
# STT-MRAM

> 자기터널접합(MTJ) 소자의 전자 스핀 자화 방향을 전류 스핀전달토크로 반전시켜 데이터를 저장하는 무한 내구성의 초고속 비휘발성 메모리.

STT-MRAM(Spin-Transfer Torque Magnetoresistive RAM, 스핀전달토크 자기메모리)은 전하를 충전하는 기존 DRAM/NAND와 달리, 전자의 양자역학적 **스핀(Spin) 자화 방향**을 이용하여 비휘발성 데이터를 저장하는 차세대 자기 메모리다. 핵심 셀 소자는 두 개의 강자성체(Ferromagnetic, 주로 CoFeB) 층 사이에 나노미터 두께의 유전체 얇은 산화막 터널 장벽($MgO$)이 끼워진 **MTJ(Magnetic Tunnel Junction, 자기터널접합)** 아키텍처로 이루어진다.

MTJ의 데이터 저장 물리 메커니즘은 터널 자기저항(TMR, Tunnel Magnetoresistance) 현상에 기반한다:
1. **고정층(Fixed/Pinned Layer)**: 자화 방향이 한 방향으로 강하게 고정된 자성층.
2. **자유층(Free Layer)**: 외부 스핀 전류에 의해 자화 방향이 가변적으로 반전되는 자성층.
두 자성층의 자화 방향이 수평/수직으로 평행(Parallel, P)할 때는 전자 터널링 확률이 높아 저항이 낮고(비트 0), 반평행(Anti-Parallel, AP)할 때는 저항이 높아진다(비트 1).

STT-MRAM은 스핀 편향된(Spin-Polarized) 고에너지 전자가 자유층을 통과할 때 전자의 스핀 각운동량이 자유층 자화에 전달되어 자화 방향을 스위칭하는 스핀전달토크(Spin-Transfer Torque) 현상을 이용한다. 이로 인해 유기적인 전하 이동이나 물리적 절연막 파괴 과정이 없어 **쓰기 내구성(Endurance > $10^{12}$ 회)**이 거의 무한대에 가까우며, 나노초(ns) 단위의 빠른 DRAM급 동작 속도와 비휘발성을 동시에 만족한다.

현업 패브리케이션 엔지니어링에서는 파운드리 28nm~14nm 로직 백엔드(BEOL) 메탈 층 사이에 MTJ 소자를 식각 손상 없이 내장하는 임베디드 메모리(eMRAM) 솔루션으로 상용화되어, MCU 및 AI SoC의 SRAM/eFlash 대체재로 광범위하게 채택되고 있다. 한편, STT-MRAM의 임계 쓰기 전류를 더욱 낮추고 회로를 분리하기 위해 스핀 궤도 토크를 이용하는 **SOT-MRAM(Spin-Orbit Torque MRAM)**으로의 진화 연구가 차세대 초저전력 캐시 메모리 분야에서 진행되고 있다.

## 관계
- 스핀트로닉스 기술 기반의 대표적 차세대 비휘발성 임베디드 메모리(eNVM)다.
- [[FeFET]] 및 [[ReRAM]]과 함께 SRAM/DRAM의 동작 속도와 비휘발성을 융합하려는 차세대 규격 경쟁을 형성한다.

## 출처
- [[IEEE Transactions on Magnetics]]
- [[Nature Materials]]
