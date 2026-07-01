---
type: concept
title: FinFET
aliases: [FinFET, 핀셋, Fin Field-Effect Transistor, 3차원 핀 트랜지스터]
domain: [semiconductor]
tags: [소자, 트랜지스터, 공정, Sub-22nm]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[MOSFET]]", "[[Short-Channel Effects]]", "[[DIBL]]"]
relates_to: ["[[GAAFET]]", "[[CFET]]", "[[HKMG]]"]
sources: ["[[Chenming Hu et al., FinFET research papers]]", "[[Intel 22nm Announcement]]"]
---
# FinFET

> 평면 채널을 얇은 3차원 수직 지느러미(Fin) 모양으로 입체화하여 게이트가 채널의 3면을 감싸도록 설계한 3차원 트랜지스터.

FinFET(Fin Field-Effect Transistor)은 UC 버클리의 첸밍 후(Chenming Hu) 교수 연구진이 제안하고 2011년 인텔이 22nm 공정에 세계 최초로 상용화(Tri-Gate)한 3차원 입체 트랜지스터 구조다. 기존의 2D 평면(Planar) MOSFET이 채널 상단 1개 면에서만 게이트 전계를 인가했던 한계를 극복하여, 수직으로 우뚝 솟은 실리콘 핀(Fin)의 양 측면과 상부 등 3개 면을 게이트 물질이 완전히 둘러싸도록 설계되었다.

FinFET의 도입은 반도체 미세화 역사에서 가장 중요한 정전기적 혁명으로 평가받는다. 3면에서 전계를 인가함으로써 게이트의 채널 조절 능력이 비약적으로 상승하여, 22nm 이하 미세 노드에서 심화되던 [[Short-Channel Effects|단채널 효과(SCE)]]와 [[DIBL|드레인 유도 장벽 낮춤(DIBL)]], 서브스레쇼운드 누설 전류를 극적으로 suppression시켰다. 이를 통해 동일한 전력 소모에서 37% 이상의 성능 향상을 달성하거나, 동일 성능에서 전력 소비를 절반 이하로 줄였다.

그러나 FinFET 역시 3nm 이하 공정 노드에 이르러 물리학적 제약에 봉착했다. 첫째, 핀의 폭($W_{fin}$)을 5nm 이하로 극도로 얇게 깎아야 정전기적 제어력이 유지되는데, 이에 따른 양자 가둠 효과(Quantum Confinement Effect)로 캐리어 이동도가 저하되고 핀 측면의 결정 결함 및 러프니스(Line Edge Roughness, LER)가 산란을 유발한다. 둘째, 핀의 구동 전류 능력이 핀의 높이($H_{fin}$)에 고정되므로, 구동력을 늘리기 위해 핀의 개수를 정수 배(1-fin, 2-fin 등)로만 증설할 수 있어 디스크리트(Discrete)한 레이아웃 제약이 발생한다. 이러한 3면 제어의 한계와 양자적 열화 현상은 게이트가 4면을 완전히 감싸는 [[GAAFET]] 아키텍처로의 전환을 유발했다.

## 관계
- 평면 [[MOSFET]]의 물리적 단채널 한계를 극복하며 22nm~3nm 노드를 지배한 핵심 3D 소자 아키텍처다.
- 게이트 제어 면적을 3면에서 4면 전면으로 확장하는 [[GAAFET|GAAFET(MBCFET)]] 기술의 직접적인 전구체다.
- 미세한 핀의 스페이서 형성 및 게이트 전극 수용을 위해 [[HKMG]] 및 [[ALD]] 공정과 결합하여 양산되었다.

## 출처
- [[Chenming Hu et al., FinFET research papers]]
- [[Intel 22nm Announcement]]
