---
type: concept
title: GAAFET
aliases: [Gate-All-Around FET, MBCFET, RibbonFET, Nanosheet FET, 게이트올어라운드]
domain: [semiconductor]
tags: [소자, 트랜지스터, 공정, Sub-3nm]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[FinFET]]", "[[Short-Channel Effects]]", "[[Subthreshold Swing]]"]
relates_to: ["[[CFET]]", "[[BSPDN]]", "[[High-NA EUV]]"]
sources: ["[[IEEE IEDM]]", "[[VLSI Technology Symposium]]"]
---
# GAAFET

> 게이트가 채널의 4개 면을 완전히 둘러싸서 극극의 정전기적 제어력을 달성하고 단채널 효과를 억제하는 3차원 트랜지스터 아키텍처.

[[FinFET]]이 3개 면(상단 및 양 측면)에서 채널을 제어했던 것과 달리, GAAFET(Gate-All-Around Field-Effect Transistor)은 얇은 나노시트(Nanosheet) 또는 나노와이어(Nanowire) 형태의 채널을 형성하여 게이트 물질이 채널의 사방을 완전히 감싸는 구조다. 게이트 제어력(Gate Control)의 극대화는 채널 길이($L_{g}$)가 10nm 이하로 축소될 때 발생하는 [[Short-Channel Effects|단채널 효과(SCE)]]와 누설 전류(Off-state Leakage Current, $I_{off}$)를 획기적으로 낮춘다. 또한 아형 물리량인 [[Subthreshold Swing|서브스레쇼운드 스윙(SS)]]을 상온 이론 한계치인 $60\text{ mV/dec}$에 매우 가깝게 개선할 수 있다.

산업계에서는 단순 와이어 형태보다 구동 전류($I_{on}$) 확보에 유리한 나노시트 형상을 채택하고 있으며, 삼성전자는 이를 MBCFET(Multi-Bridge Channel FET), Intel은 RibbonFET으로 칭한다. 나노시트 GAAFET의 결정적 공학적 장점은 폭($W_{ns}$)을 가변적으로 설계할 수 있다는 점이다. FinFET에서는 구동력을 높이려면 핀의 개수(Fin Count)를 정수 배(1-fin, 2-fin 등)로만 늘릴 수 있어 레이아웃 유연성이 떨어졌으나, GAA는 동일한 풋프린트 내에서 Lithography 과정을 통해 나노시트의 폭을 연속적으로 조절함으로써 전력 소비와 성능 간의 세밀한 셀 타임 매칭이 가능하다.

GAAFET 제조 공정의 핵심 난제는 Si/SiGe 이종 에피텍셜(Epitaxial) 슈퍼라티스(Superlattice) 적층 구조에서 SiGe 층만 선택적으로 식각하는 [[ALE|선택적 습식/건식 식각]] 기술이다. 이 과정에서 나노시트 사이의 미세한 간격(Suspened Nanosheet Gap)에 단층 수준의 고유전율 절연막(High-k Gate Dielectric)과 워크펑션 금속(Work Function Metal)을 공극(Void) 없이 완벽히 메우는 ALD(Atomic Layer Deposition) 공정 제어가 필수적이다. 또한, 게이트와 소스/드레인 간의 기생 용량(Parasitic Capacitance)을 줄이기 위해 나노시트 양 끝단에 내측 절연막을 형성하는 내장 스페이서(Inner Spacer) 공정의 균일도가 소자의 릴라이어빌리티(Reliability)를 좌우한다.

## 관계
- [[FinFET]]의 정전기적 제어 한계를 극복하기 위해 등장한 직계 후속 아키텍처다.
- [[CFET]]은 GAAFET의 nFET과 pFET을 수평이 아닌 수직으로 적층하여 풋프린트를 절반으로 줄이는 차세대 구조다.
- [[BSPDN]]과 결합하여 나노시트 트랜지스터 상부의 신호 배선 congestion 및 IR Drop 문제를 근본적으로 해결한다.

## 출처
- [[IEEE IEDM]]
- [[VLSI Technology Symposium]]
