---
type: concept
title: Ruthenium Interconnect
aliases: [Ruthenium Interconnect, 루테늄 배선, Ru 금속 배선, 차세대 금속 배선]
domain: [semiconductor]
tags: [공정, 배선, BEOL, 신소재, Sub-2nm]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[MOSFET]]"]
relates_to: ["[[BSPDN]]", "[[GAAFET]]", "[[CFET]]"]
sources: ["[[IEEE International Interconnect Technology Conference (IITC)]]", "[[Imec Technology Roadmap]]"]
---
# Ruthenium Interconnect

> 구리(Cu) 배선의 스케일링 한계를 넘어서기 위해 라이너 없이 10nm 이하 미세 피치에서 극소 저항과 일렉트로마이그레이션 저항성을 제공하는 차세대 배선 금속.

Ruthenium Interconnect(루테늄 금속 배선)는 Sub-2nm 반도체 노드의 백엔드(BEOL, Back-End-of-Line) 금속 배선층에서 수십 년간 표준으로 사용되어 온 구리(Cu) 및 텅스텐(W)을 대체하기 위해 개발된 차세대 초미세 금속 배선 기술이다. 구리는 원천적 비저항이 낮아 뛰어난 전도체이나, 배선 폭이 12nm 이하로 줄어들면 두 가지 치명적인 물리적 한계에 부딪힌다.

첫째, 구리 원자가 주변 절연막(Low-k)으로 확산 침투하는 것을 막기 위해 반드시 확산 방지막(Barrier/Liner, 주로 $TaN/Ta$)을 두껍게 둘러싸야 한다. 배선 폭이 수 나노미터로 좁아지면 전체 배선 면적 중 전기가 흐르지 않는 확산 방지막이 차지하는 비중이 과도해져 전도성 구리의 실효 면적이 급격히 줄어든다. 둘째, 전자의 평균 자유 공정(Mean Free Path)이 구리의 경우 약 39nm로 커서, 배선 두께가 이보다 얇아지면 결정립계(Grain Boundary) 및 표면 전산란(Surface Scattering)으로 인해 저항이 지수함수적으로 급증한다.

반면 루테늄(Ru) 금속은 두 가지 물리적 우위 특성을 나타낸다:
1. **노-라이너(No-Liner / Ultra-thin Liner) 증착**: 루테늄은 유전체 확산 안정성이 뛰어나 확산 방지막을 없애거나 1nm 이하의 극박 라이너만으로도 배선을 형성할 수 있어, 실제 전류가 흐르는 실효 체적 금속 면적을 최대로 확보한다.
2. **높은 일렉트로마이그레이션(Electromigration, EM) 저항성**: 루테늄은 융점이 2,334℃로 구리(1,085℃)보다 훨씬 높아, 높은 전류 밀도 환경에서도 전자의 충격에 의해 금속 원자가 튕겨 나가는 EM 현상 및 공극(Void) 형성에 강한 내구성을 지닌다.

현업 엔지니어링 챌린지는 루테늄의 화학적 플라즈마 건식 식각이 지극히 까다롭다는 점이다. 기존 구리처럼 다마신(Damascene) 공정으로 유전체를 깎고 금속을 채우는 방식 외에도, 루테늄을 먼저 얇게 층층이 적층한 뒤 직접 식각(Direct Metal Etching)하여 세미 다마신(Semi-Damascene) 아키텍처를 구성하는 새로운 공정 방식이 도입되고 있다. 루테늄 외에도 몰리브덴(Mo) 및 코발트(Co) 등의 백금족 신금속 배선 소재 연구가 [[BSPDN]] 전면 신호 라인 극소화 기술과 유기적으로 결합되고 있다.

## 관계
- Sub-2nm 미세 노드에서 구리(Cu) 배선의 RC Delay 및 EM 물리 한계를 고전적으로 상쇄하는 차세대 금속 배선이다.
- 신호 라인 배선 공간 확보를 극대화하는 [[BSPDN|후면 전력 공급망(BSPDN)]] 기술과 결합하여 실효 초고속 칩 레이아웃을 완성한다.

## 출처
- [[IEEE International Interconnect Technology Conference (IITC)]]
- [[Imec Technology Roadmap]]
