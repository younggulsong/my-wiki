---
type: concept
title: EUV
aliases: [Extreme Ultraviolet Lithography, 극자외선 노광, 0.33 NA EUV, ASML EUV]
domain: [semiconductor]
tags: [공정, 리소그래피, 노광, Sub-7nm]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[MOSFET]]"]
relates_to: ["[[High-NA EUV]]", "[[Multi-Patterning]]", "[[GAAFET]]"]
sources: ["[[ASML Technology Whitepaper]]", "[[SPIE Lithography Conference]]"]
---
# EUV

> 13.5nm 파장의 극자외선 광원을 이용하여 7nm 이하 미세 반도체 회로를 웨이퍼에 투영 패터닝하는 노광 기술.

EUV(Extreme Ultraviolet Lithography, 극자외선 노광)는 기존 불화아르곤 수중침전(ArFi, 193nm 파장) 노광 공정의 해상도 한계를 극복하기 위해 도입된 초미세 반도체 리소그래피 기술이다. 네덜란드 ASML이 독점 공급하는 EUV 스캐너(Twinscan NXE 시리즈)는 **13.5nm**의 대단히 짧은 플라즈마 파장을 사용한다. 레이케이 레이놀즈 해상도 공식 $R = k_1 \frac{\lambda}{\text{NA}}$에 따라, 파장($\lambda$)이 193nm에서 13.5nm로 14배 이상 획기적으로 줄어듦으로써 미세 회로 패턴 형성 능력이 비약적으로 향상되었다.

EUV 광원은 자연계의 모든 공기, 수증기, 렌즈 글래스에 거의 100% 흡수되는 치명적인 물리학적 특성을 갖는다. 따라서 EUV 시스템 내부 전체는 고진공(High Vacuum) 상태로 유지되며, 굴절 레이저 렌즈 대신 몰리브덴과 실리콘(Mo/Si)을 40쌍 이상 정밀하게 층층이 쌓아 올린 특수 다층 반사경(Bragg Reflector Mirror, 반사율 ~70%) 광학계를 사용한다. 광원 생성 역시 고출력 CO2 레이저를 초당 5만 회 이상 떨어지는 미세 주석(Sn) 물방울에 조사하여 20만 도 이상의 고온 플라즈마를 발생시키는 극도로 복잡한 메커니즘을 거친다.

EUV 기술의 도입은 ArFi 기반의 복잡한 Multi-Patterning(QSA/SADP) 공정 단수를 한 번의 노광(Single Exposure)으로 대체하여 제조 턴어라운드 타임(TAT)과 불량 위험을 대폭 낮추었다. 수율 및 양산성 확립의 최대 쟁점은 노광 시 마스크(Mask)를 이물질 오염으로부터 보호하는 극박 펠리클(Pellicle, 한도 투과율 >90%)의 열적/기계적 내구성 확보와, 투영 광자가 부족하여 발생하는 광자 샷 노이즈(Photon Shot Noise) 및 포토레지스트 찌그러짐(Line Edge Roughness, LER)을 억제하는 공정 제어 기술이다.

## 관계
- 기존 불화아르곤(ArFi) 노광의 물리적 한계를 깨고 7nm~3nm 노드 미세화를 이끈 핵심 노광 공정이다.
- 노광 분해능을 극한으로 높이기 위해 개구수를 0.33에서 0.55로 올린 [[High-NA EUV]] 기술의 직접적 기반이다.
- 복잡한 [[Multi-Patterning]] 공정을 단순화하며 [[GAAFET]] 및 [[HKMG]] 공정의 초미세 패턴 레이아웃을 전사한다.

## 출처
- [[ASML Technology Whitepaper]]
- [[SPIE Lithography Conference]]
