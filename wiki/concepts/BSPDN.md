---
type: concept
title: BSPDN
aliases: [Backside Power Delivery Network, 후면 전력 공급망, PowerVia, Nanosheet with PowerVia]
domain: [semiconductor]
tags: [공정, 배선, Sub-2nm, 트랜지스터]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[GAAFET]]", "[[FinFET]]"]
relates_to: ["[[CFET]]", "[[High-NA EUV]]", "[[Hybrid Bonding]]"]
sources: ["[[IEEE IEDM]]", "[[Intel Technology Roadmap]]", "[[TSMC A16 Tech Symposium]]"]
---
# BSPDN

> 전력 공급 배선망을 웨이퍼 전면(Frontside)에서 후면(Backside)으로 이전하여 신호 병목과 IR Drop을 해소하는 2nm 이하 로직 배선 아키텍처.

BSPDN(Backside Power Delivery Network, 후면 전력 공급망)은 지난 수십 년간 반도체 칩 표면(Frontside)에 신호 배선(Signal Interconnect)과 전력 배선(Power Delivery Network, VDD/VSS)을 함께 빽빽하게 배치하던 고전적 금속 배선 패러다임을 완전히 뒤엎은 첨단 배선 기술이다. Intel에서는 이를 PowerVia로 칭하며, TSMC는 A16(1.6nm) 공정부터 N2P/A16 아키텍처에 본격 도입한다.

트랜지스터 및 배선 스케일링이 Sub-2nm 노드로 진입함에 따라 전면 금속 배선층(BEOL, Back-End-of-Line)의 기생 저항(R)과 기생 용량(C)에 의한 **RC Delay** 및 전압 강화 현상인 **IR Drop**이 저전력·고성능 동작의 심각한 물리적 방해 요소로 부상했다. BSPDN은 VDD 및 GND를 공급하는 굵은 전력 선로를 실리콘 기판의 뒷면(Backside)으로 분리 이설함으로써 전면 금속 층을 오직 신호 라인(Signal Routing) 전용으로 100% 활용하게 한다. 이로써 신호 울퉁불퉁함 및 배선 래칫 혼잡도(Congestion)가 크게 감소하고, 실효 표준 셀 면적을 15~20% 절감할 수 있다.

BSPDN 공정의 핵심 엔지니어링 챌린지는 **웨이퍼 극박화(Wafer Thinning)** 및 **nTSV/BSV(Nano TSV / Backside Via)** 형성 공정이다. 전면 소자 및 배선 공정이 완결된 웨이퍼의 전면에 캐리어 웨이퍼(Carrier Wafer)를 저온 [[Hybrid Bonding|본딩]]으로 접합한 뒤, 원래 실리콘 웨이퍼의 뒷면을 화학적·기계적 연마(CMP) 공정을 통해 불과 수백 나노미터(nm) 수준의 수평 두께로 극도로 깎아낸다. 이후 웨이퍼 후면에서 소자의 소스/드레인 콘택트 부위까지 정밀하게 뚫고 들어가는 나노 크기의 통로(Nano-TSV 또는 Buried Power Rail, BPR)를 식각하고 금속을 채워 전력을 직접 소자 내부로 주입한다.

이 과정에서 깎아낸 웨이퍼 후면의 수평 열화(Warping)와 기계적 응력(Stress), 그리고 전면 소자와 후면 비아 간의 오차 범위를 nm 단위로 맞추는 고난도 어라인먼트 및 계측(Metrology) 기술이 양산 수율 및 릴라이어빌리티를 좌우하는 핵심 기술 변수다.

## 관계
- [[GAAFET]] 및 차세대 [[CFET]] 구조의 표준 셀 면적 활용성을 극대화하는 필수 배선 기술이다.
- 공정 진행 시 캐리어 웨이퍼 접합과 후면 배선 층 구조 형성을 위해 [[Hybrid Bonding]] 공정이 직접 적용된다.
- 전면 금속 배선 층의 라우팅 밀도가 낮아짐에 따라 [[High-NA EUV]]의 단일 패터닝 설계 부담을 완화해 주는 상호보완적 역할을 한다.

## 출처
- [[IEEE IEDM]]
- [[Intel Technology Roadmap]]
- [[TSMC A16 Tech Symposium]]
