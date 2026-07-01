---
type: concept
title: DRAM
aliases: [Dynamic Random-Access Memory, 동적 임의 접근 메모리, 디램, 1T1C]
domain: [semiconductor]
tags: [메모리, DRAM, 휘발성메모리, 기초]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[MOSFET]]"]
relates_to: ["[[3D DRAM]]", "[[HBM]]", "[[CXL]]", "[[HKMG]]"]
sources: ["[[Keeth et al., DRAM Circuit Design]]", "[[IEEE Solid-State Circuits Magazine]]"]
---
# DRAM

> 트랜지스터 1개와 캐패시터 1개(1T1C)로 셀을 구성하여 전하 저장을 통해 데이터를 기억하는 휘발성 고속 주기억장치.

DRAM(Dynamic Random-Access Memory)은 현대 모든 컴퓨팅 시스템의 주 메모리(Main Memory)로 사용되는 휘발성 반도체 메모리다. 로버트 데나드(Robert Dennard)가 1966년 발명한 이래 1개의 셀 트랜지스터(Access Transistor)와 1개의 전하 저장 캐패시터(Storage Capacitor)로 이루어진 단순하고 조밀한 **1T1C 구조**를 60년 가까이 표준으로 유지해 오고 있다.

DRAM의 데이터 기억 물리 메커니즘은 캐패시터에 전자 전하가 충전되어 있는지(비트 1, $V_{dd}$) 또는 방전되어 있는지(비트 0, $0\text{V}$)에 기반한다. 데이터를 읽을 때는 셀 트랜지스터를 턴온시켜 캐패시터 전하와 비트라인(Bitline)의 전하 재분배(Charge Sharing) 현상을 일으키고, 이를 감지 증폭기(Sense Amplifier, SA)가 미세 전압 차이($\Delta V$)로 판별한다:
$$\Delta V = \frac{V_{dd}}{2} \cdot \left( \frac{C_s}{C_s + C_b} \right)$$
여기서 $C_s$는 셀 캐패시터 용량, $C_b$는 비트라인 기생 용량이다. 전하 재분배 과정에서 기존 데이터가 파괴되므로 읽기 후 자동으로 다시 데이터를 재기록하는 파괴적 읽기(Destructive Read) 특성을 가진다. 또한 캐패시터의 p-n 접합 및 유전막을 통한 자연 누설 전류로 인해 전하가 시간이 지남에 따라 유출되므로, 일정 주기(보통 64ms 이내)마다 전하를 다시 충전해 주는 **리프레시(Refresh)** 동작이 필수적이다.

10nm 이하 미세 노드(1a, 1b, 1c, 1d nm)로 진입하면서 DRAM 스케일링은 심각한 수평 풋프린트 한계에 도달했다. 미세화될수록 셀 캐패시터의 면적이 줄어들어 센싱 전압 차이($\Delta V$)를 확보하기 위한 임계 용량(약 $25\text{ fF/cell}$)을 채우기 어려워진다. 이를 위해 원통형 3D 실린더 캐패시터의 높이를 극단적으로 높이는 [[HAR Etching]] 공정과 high-k 유전막([[HKMG]])을 투입했으나, 물리적 붕괴(Structural Collapse) 위험 및 비트라인 간 간섭(Cross-talk)으로 인해 평면 1T1C DRAM은 스케일링 데드엔드에 직면했으며, 이를 해결하기 위해 채널을 수직으로 세우는 [[3D DRAM]] 아키텍처로의 전환이 진행 중이다.

## 관계
- 고성능 시스템 및 AI 컴퓨팅을 위해 초고대역폭 패키징 구조로 적층 발전된 기술이 [[HBM]]이다.
- 평면 수평 미세화 스케일링 한계를 돌파하기 위한 차세대 구조가 [[3D DRAM]]이다.
- 데이터센터 주메모리 확장 및 이종 메모리 공유를 위한 인터커넥트 아키텍처가 [[CXL]]이다.

## 출처
- [[Keeth et al., DRAM Circuit Design]]
- [[IEEE Solid-State Circuits Magazine]]
