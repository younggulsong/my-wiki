---
type: concept
title: HAR Etching
aliases: [High Aspect Ratio Etching, 고종횡비 식각, 딥 트렌치 식각, HARC]
domain: [semiconductor]
tags: [공정, 식각, 3D메모리, Sub-3nm]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[MOSFET]]"]
relates_to: ["[[3D NAND]]", "[[3D DRAM]]", "[[CFET]]", "[[ALE]]"]
sources: ["[[Lam Research Technical Papers]]", "[[Tokyo Electron Technical Journal]]"]
---
# HAR Etching

> 수평 폭 대비 깊이가 50:1~100:1에 달하는 극단적인 고종횡비 미세 수직 구멍이나 트렌치를 식각 손상 없이 수직 굴착하는 건식 식각 기술.

HAR Etching(High Aspect Ratio Etching, 고종횡비 식각)은 단면 수평 폭(Diameter/Width) 대비 수직 식각 깊이(Depth)의 비율인 종횡비(Aspect Ratio, AR)가 50:1을 초과하여 100:1 수준에 육박하는 초미세 깊은 홀(Deep Hole)이나 트렌치를 수직 직각으로 깎아내는 극한의 식각 공정이다. 주로 300단 이상으로 층수가 높아지는 [[3D NAND]]의 채널 홀(Channel Hole) 식각과, 고용량 DRAM의 셀 캐패시터(Capacitor) 트렌치 형성 공정에 집중 사용된다.

HAR 식각은 일반 건식 식각과 달리 깊이가 깊어질수록 구멍 입구와 바닥(Bottom) 간의 거대한 물리학적 전하 차이와 화학 가스 공급 병목 현상에 직면한다. 식각 과정에서 발생하는 주요 현업 물리 챌린지는 다음과 같다:
1. **이온 수송 저해 및 종횡비 의존 식각 (ARDE / Microloading)**: 구멍이 깊어질수록 플라즈마 이온과 입자가 입구 측벽에 부딪혀 바닥까지 닿지 못하고 식각 속도가 수직 지수함수적으로 느려지는 현상.
2. **보잉(Bowing) 및 막힘(Clogging)**: 구멍 중간 부위 상단 측벽이 과도하게 화학 식각되어 항아리처럼 부풀어 오르거나(Bowing), 식각 부산물 폴리머가 입구를 막아버리는 현상.
3. **바닥 미세 틸팅 및 휨 (Tilting / Twisting)**: 이온 전하의 마이크로 충전(Micro-charging) 균형이 깨져 수직 굴착 궤적이 측면으로 휘어져 하부 회로와 합선(Short)을 일으키는 현상.

이러한 물리학적 장애를 극복하기 위해 최선단 패브리케이션에서는 플라즈마 전하 에너지를 가변 인가하는 **극저온 식각(Cryogenic Etching, -60℃ 이하)** 및 **초고주파 멀티 펄스 플라즈마(Pulsed RF Plasma)** 기술이 투입된다. 극저온 환경에서는 측벽에 화학적 보호 수지 폴리머 박막이 강하게 형성되어 보잉 현상을 근본 방지하며, 바닥면만 강한 직진성 이온 빔 충격으로 수직 식각하여 60:1 이상의 딥 홀을 수직 공직 직선으로 관통할 수 있게 한다.

## 관계
- 300단 이상의 수직 셀 층을 관통하는 [[3D NAND]] 및 차세대 [[3D DRAM]] 캐패시터 형성의 핵심 관문 공정이다.
- 수직 전극을 높게 쌓아 올려야 하는 3D [[CFET]] 공정의 하부 Via 식각 수율을 좌우한다.

## 출처
- [[Lam Research Technical Papers]]
- [[Tokyo Electron Technical Journal]]
