---
type: concept
title: Silicon Interposer
aliases: [Silicon Interposer, 실리콘 인터포저, TSV Interposer, 2.5D 인터포저]
domain: [semiconductor]
tags: [패키징, 첨단패키징, 2.5D집적, 이종집적]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[MOSFET]]"]
relates_to: ["[[CoWoS]]", "[[HBM]]", "[[Hybrid Bonding]]", "[[Glass Substrate]]"]
sources: ["[[IEEE Transactions on Components, Packaging and Manufacturing Technology]]", "[[TSMC Packaging Whitepaper]]"]
---
# Silicon Interposer

> 로직 다이와 HBM 메모리 사이를 실리콘 기판 기반의 초미세 백엔드 금속 배선과 TSV로 결합하는 2.5D 이종 집적 매개체.

Silicon Interposer(실리콘 인터포저)는 메인 유기 패키지 기판(Substrate)과 상부의 고성능 반도체 다이(SoC/GPU 및 HBM) 사이에 위치하여, 칩 간 수평 초미세 인터커넥트 연결을 매개하는 실리콘 웨이퍼 기반의 2.5D 패키징 핵심 구성 요소다.

일반적인 유기 PCB 패키지 기판은 디자인 규칙상 배선 피치(Pitch)를 10µm 이하로 조밀하게 만들기 어렵다. 반면 실리콘 인터포저 기술은 반도체 웨이퍼 패브리케이션 공정(BEOL)을 동일하게 적용하므로, **0.8µm~2µm 수준의 울트라 파인 배선 피치(Ultra-fine Sub-micron Line/Space)**를 구현할 수 있다. 이를 통해 프로세서 다이(GPU/NPU)와 수평 배치된 [[HBM]] 메모리 다이 간의 **1024-bit 이상 광대역폭 신호 라인**을 마이크로범프(Microbump)를 거쳐 손실 없이 1:1 결합한다.

실리콘 인터포저 내부에는 수직으로 실리콘 기판을 관통하여 하부 유기 기판으로 전력과 신호를 전달하는 **TSV(Through-Silicon Via)** 미세 기둥 전극들이 빽빽하게 형설되어 있다. 실리콘 인터포저 공정의 최첨단 쟁점은 인터포저 레티클 사이즈(Reticle Size) 한계 극복이다. 광학 노광 스캐너의 단일 필드 한계($858\text{ mm}^2$)를 넘어 AI 가속기 다이 1개와 HBM 6~8개를 한 번에 수용하기 위해, 복수의 인터포저 마스크 패턴을 스티칭(Reticle Stitching)하여 **풀 레티클 사이즈의 3~4배($3,000\text{ mm}^2$ 이상)**에 달하는 거대한 실리콘 인터포저 바다를 제조하는 고난도 공정이 적용되고 있다.

실리콘 인터포저는 높은 단가와 TSV 형성 공정의 복잡성으로 인해, 실리콘 다이 전체 대신 신호 결합 부위에만 작은 실리콘 브릿지를 삽입하는 기술(Intel EMIB)이나, 비용을 절감하기 위한 차세대 유기/글래스 기반 인터포저([[Glass Substrate]]) 연구로 다변화되고 있다.

## 관계
- TSMC의 2.5D 대표 첨단 패키징 솔루션인 [[CoWoS|CoWoS-S]] 패키징의 핵심 기판 재료다.
- 초고대역폭 메모리인 [[HBM]]과 AI 프로세서 간 수평 신호 라인 결합을 매개한다.
- 실리콘 단가 및 고주파 전력 손실을 보완하기 위해 차세대 [[Glass Substrate|글래스 기판(Glass Substrate)]] 기술이 강력한 대체재로 부상하고 있다.

## 출처
- [[IEEE Transactions on Components, Packaging and Manufacturing Technology]]
- [[TSMC Packaging Whitepaper]]
