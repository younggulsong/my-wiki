---
type: concept
title: Glass Substrate
aliases: [Glass Substrate, 유리 기판, 차세대 패키징 기판, 유리기판 패키징]
domain: [semiconductor]
tags: [패키징, 첨단패키징, 신소재, 차세대기판, AI반도체]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Silicon Interposer]]"]
relates_to: ["[[CoWoS]]", "[[Foveros]]", "[[UCIe]]"]
sources: ["[[Intel Glass Substrate Announcement]]", "[[SK Absolics Technical Papers]]", "[[IEEE ECTC]]"]
---
# Glass Substrate

> 유기 수지 패키지 기판의 변형과 열 한계를 극복하고 실리콘 인터포저급의 극미세 라우팅과 평탄도를 제공하는 차세대 유리 소재 패키지 기판.

Glass Substrate(유리 기판)는 2030년을 목표로 인텔, SK absolics, 삼성전기 등 글로벌 최고 반도체 제국들이 사활을 걸고 개발 중인 차세대 첨단 패키지 기판 소재 기술이다. 지난 수십 년간 반도체 칩을 실장하는 메인 패키지 기판은 에폭시 계열 유기 합성 수지(FC-BGA 등)를 기반으로 제작되었으나, 대형 AI 가속기 칩 패키지의 크기가 $100\text{mm} \times 100\text{mm}$ 이상으로 커지면서 치명적인 물리학적 열화 한계에 도달했다.

유기 기판은 열팽창 계수(CTE)가 높아 고온 공정 및 동작 시 기판이 굴곡지게 휘어지는 **워피지(Warping) 현상**과 열적 변형이 심하며, 표면이 울퉁불퉁하여 2µm 이하의 미세 회로 패턴 라우팅이 불가능하다. 반면 글래스(유리) 소재 기판은 세 가지 압도적인 물리화학적 소재 우위를 가진다:
1. **극상의 표면 평탄성 및 초미세 배선**: 유리의 매끄러운 물리 표면 특성 덕분에 [[Silicon Interposer|실리콘 인터포저]] 수준의 **1µm급 극미세 신호 패턴(Line/Space)**을 직접 기판상에 전사할 수 있다. 이로 인해 고가의 실리콘 인터포저를 굳이 중간에 삽입하지 않고도 칩과 칩을 직접 고밀도 연결할 수 있다.
2. **열적/기계적 강건성과 zero-워피지**: 유리의 높은 열적 안정성 덕분에 칩 크기가 기하급수적으로 커져도 공정 중 휨 현상이 거의 없어, 칩 적층 수율을 기하급수적으로 끌어올린다.
3. **우수한 전력/고주파 신호 제어**: 유리의 높은 절연체 임피던스와 저손실 특성으로 고주파 신호 손실 및 전력 소비를 30% 이상 줄여준다.

글래스 기판 공정의 핵심 기술 과제는 유리 판에 균열(Crack)이나 기계적 결함 없이 수백만 개의 미세 구멍을 뚫고 금속을 채우는 **TGV(Through-Glass Via, 유리 관통 비아)** 식각 기술이다. 레이저 레이저 유도 에칭(Laser-Induced Deep Etching) 기법을 사용하여 레이저로 미세 변형을 일으킨 뒤 화학적으로 에칭하여 균열 없는 매끈한 TGV를 관통시키는 공정이 핵심 현업 노하우다. 글래스 기판은 2020년대 후반부터 차세대 AI 가속기 칩셋 및 초고속 데이터센터 서버 패키징의 거대한 패러다임 전환을 이끌 게임 체인저로 지목되고 있다.

## 관계
- 기존 유기 FC-BGA 기판의 열적 워피지 한계를 극복하며, 고가의 [[Silicon Interposer|실리콘 인터포저]] 역할을 직접 대체 또는 흡수하는 차세대 기판 솔루션이다.
- [[CoWoS]] 및 [[Foveros]] 같은 프리미엄 2.5D/3D 패키징 플랫폼의 물리 하부 매개체로 도입되어 초고속 전력 및 신호 전달 성능을 획기적으로 높인다.

## 출처
- [[Intel Glass Substrate Announcement]]
- [[SK Absolics Technical Papers]]
- [[IEEE ECTC]]
