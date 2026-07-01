---
type: concept
title: 2D Materials
aliases: [2D Materials, 2차원 반도체 소재, TMD, MoS2, WS2, 원자층 반도체]
domain: [semiconductor]
tags: [소자, 신소재, 차세대반도체, Sub-1nm]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[GAAFET]]", "[[CFET]]"]
relates_to: ["[[Short-Channel Effects]]", "[[Subthreshold Swing]]"]
sources: ["[[Nature Materials]]", "[[ACS Nano]]"]
---
# 2D Materials

> 원자 한 두개 두께의 단층 구조를 가져 표면 단차 dangling bond가 없고 Sub-1nm 채널에서도 극상의 정전기적 제어력을 유지하는 차세대 반도체 신소재.

2D Materials(2차원 반도체 소재)는 원자 수준의 극박 두께(Single-atom Layer, ~0.7nm)를 갖는 결정질 물질로, 대표적으로 전이금속 디찰코게나이드(Transition Metal Dichalcogenides, TMDs) 계열인 전이금속 산화물/황화물($MoS_2, WS_2, WSe_2$) 및 흑린(Black Phosphorus) 등이 포함된다. 실리콘(Si) 채널이 3nm 이하 두께로 얇아지면 표면 결함(Dangling Bonds)에 의한 전하 산란 및 양자 가둠 효과로 이동도가 급격히 열화되는 반면, 2D 소재는 표면에 자유 결함이 없는 완전한 반데르발스(van der Waals) 면상 결합 구조를 가져 1nm 이하의 채널 두께에서도 높은 전하 이동도를 유지한다.

2D 반도체 소재의 가장 압도적인 물리적 장점은 [[Short-Channel Effects|단채널 효과(SCE)]]에 대한 정전기적 면역력이다. 소자의 자연적 길이 파라미터 $\lambda \propto \sqrt{t_{ch} t_{ox}}$에서 채널 두께($t_{ch}$)가 1nm 이하의 원자층 수준으로 극한 축소됨에 따라, 채널 길이가 5nm 이하인 엑스타나노(Extreme sub-nm) 노드에서도 [[DIBL]] 및 문턱 전압 롤오프 없이 정상적인 스위칭 특성을 발휘할 수 있다. 이는 [[GAAFET]] 및 차세대 [[CFET]]의 나노시트 채널 두께를 원자층 한계까지 축소할 수 있는 궁극의 소재 솔루션으로 손꼽힌다.

그러나 현업 엔지니어링 및 양산 관점에서는 두 가지 치명적인 공학적 난제가 존재한다. 첫째, 대면적(300mm 웨이퍼) 단결정 에피 성장 기술의 부재다. MOCVD 공정을 통해 균일한 배향을 가진 단결정 $MoS_2$ 나노시트를 웨이퍼 전체에 균일 성장시키는 수율 확보가 지극히 어렵다. 둘째, 금속-2D 소재 접합부의 페르미 수준 고정(Fermi-level Pinning) 현상으로 인한 높은 쇼트키 장벽(Schottky Barrier) 및 옴 콘택트(Ohmic Contact) 형성 난제다. 이를 극복하기 위해 금속 원자를 2D 표면에 위상적으로 상호 침투시키거나 반데르발스 금속 콘택트를 형성하는 최선단 인터페이스 연구가 활발히 진행 중이다.

## 관계
- 실리콘(Si) 한계를 돌파하여 Sub-1nm 극미세 노드에서 [[GAAFET]] 및 [[CFET]] 채널로 적용될 차세대 신소재다.
- 원자층 두께의 극단적 정전기 제어로 [[Short-Channel Effects]]를 근본적으로 물리 무력화한다.

## 출처
- [[Nature Materials]]
- [[ACS Nano]]
