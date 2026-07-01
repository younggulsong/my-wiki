---
type: concept
title: High-NA EUV
aliases: [High Numerical Aperture EUV, High-NA 극자외선 노광, EXE:5000, 0.55 NA EUV]
domain: [semiconductor]
tags: [공정, 리소그래피, 노광, Sub-2nm]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[EUV]]", "[[Multi-Patterning]]"]
relates_to: ["[[GAAFET]]", "[[CFET]]", "[[BSPDN]]"]
sources: ["[[ASML Technical Paper]]", "[[SPIE Advanced Lithography]]"]
---
# High-NA EUV

> 개구수(NA)를 기존 0.33에서 0.55로 끌어올려 단일 노광만으로 8nm급의 극한 분해능을 구현하는 차세대 극자외선 리소그래피 기술.

High-NA EUV(High Numerical Aperture Extreme Ultraviolet Lithography)는 파장이 13.5nm인 극자외선 광원을 사용하면서, 빛을 모으는 렌즈 집광 능력인 개구수(Numerical Aperture, NA)를 기존 0.33에서 0.55로 대폭 확장한 리소그래피 노광 시스템이다. 레이케이 산출식(Rayleigh Resolution Formula) $R = k_1 \frac{\lambda}{\text{NA}}$에 따라, NA가 0.33에서 0.55로 66% 증가함으로써 해상도(Resolution, $R$) 한계가 기존 약 13nm에서 8nm 수준으로 획기적으로 개선된다. 이는 멀티 패터닝(SADP/SAQP) 없이 단일 노광(Single Exposure)으로 미세 회로 패턴을 묘화할 수 있음을 의미한다.

High-NA EUV 구현의 가장 획기적인 광학적 변혁은 비대칭 아나모픽 광학계(Anamorphic Optics)의 도입이다. 기존 0.33 NA 시스템처럼 동일한 4배율 레티클(마스크) 감축 비율을 수직·수평으로 유지할 경우, 마스크 표면에서의入射角(Incidence Angle)이 커져 마스크 박막 섀도잉 효과(Mask Shadowing Effect)에 의해 패턴 변형이 발생한다. 이를 극복하기 위해 X축(수평)은 4배율, Y축(수직)은 8배율로 축소하는 아나모픽 거울계를 채택하였다. 이로 인해 웨이퍼 상에 투영되는 필드 사이즈(Exposure Field Size)가 기존 $26\text{mm} \times 33\text{mm}$의 절반인 $26\text{mm} \times 16.5\text{mm}$ (Half-field)로 줄어드는 치명적 제약이 발생하며, 반도체 설계 칩의 레티클 스티칭(Reticle Stitching) 및 EDA 툴 레이웃 재설계가 강제된다.

또한, 0.55 NA 광학계는 초점 심도(Depth of Focus, DOF)가 급격히 얕아지는 물리학적 한계($DOF \propto \frac{\lambda}{\text{NA}^2}$)를 수반한다. 얕아진 DOF 환경에서 패턴 상을 정밀하게 전사하기 위해서는 포토레지스트(Photoresist)의 두께를 20nm 이하로 매우 얇게 형성해야 한다. 얇아진 EUV 레지스트는 식각 저항성(Etch Resistance)이 약해지므로, 금속 산화물 기반 포토레지스트(Metal Oxide Resist, MOR)와 같은 신소재 화학 소재 검증 및 극단적인 웨이퍼 평탄화(CMP) 제어 기술이 현업 패브리케이션 엔지니어링의 핵심 쟁점이다.

## 관계
- 기존 [[EUV|0.33 NA EUV]]의 트리플/쿼드러플 멀티 패터닝 공정 단수를 수평적으로 단축하여 제조 턴어라운드 타임과 불량률을 감소시킨다.
- 2nm 이하 로직 노드의 [[GAAFET]] 및 [[CFET]] 핀/시트 콘택트 및 미세 배선 층 패터닝을 구현하는 핵심 기반이다.
- 노광 필드 반토막(Half-field) 이슈는 다이 사이즈가 큰 AI 가속기 칩의 경우 차세대 [[Silicon Interposer|칩렛 패키징]]과의 유기적 연계를 필수적으로 요구한다.

## 출처
- [[ASML Technical Paper]]
- [[SPIE Advanced Lithography]]
