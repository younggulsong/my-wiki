---
type: concept
title: DSA
aliases: [Directed Self-Assembly, 유도 자기조립, 분자 자기조립 패터닝, 블록공중합체]
domain: [semiconductor]
tags: [공정, 리소그래피, 나노패터닝, 차세대공정]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Multi-Patterning]]"]
relates_to: ["[[EUV]]", "[[High-NA EUV]]"]
sources: ["[[Macromolecules]]", "[[ACS Nano]]", "[[Imec Research Papers]]"]
---
# DSA

> 블록공중합체(BCP) 고분자 소재의 자발적인 미세상 분리 현상을 가이드 패턴으로 유도하여 나노미터급 회로를 형성하는 차세대 노광 보완 기술.

DSA(Directed Self-Assembly, 유도 자기조립)는 화학적으로 서로 반응하지 않는 두 가지 이상의 고분자 사슬이 공유 결합으로 연결된 블록공중합체(Block Copolymer, BCP, 예: PS-b-PMMA)의 물리화학적 특성을 이용하는 차세대 나노 패터닝 기술이다. BCP 고분자 용액을 웨이퍼 상에 스핀 코팅한 후 적정 온도로 열처리(Annealing)하면, 각 블록 간의 상호 반발력에 의해 자발적으로 원통형(Cylinder) 또는 실린더/라멜라(Lamellar) 형태의 수나노미터 수준 초미세 상분리(Microphase Separation) 구조를 형성한다.

DSA 기술의 핵심은 화학적 또는 지형적 '가이드 패턴(Guide Pattern)'을 사전에 형성하여 무작위로 형성되는 BCP의 분자 자기조립 방향을 고도로 제어하는 데 있다. 가이드 패턴 방식은 크게 두 가지로 나뉜다:
1. **화학적 에피택시 (Chemical Epitaxy)**: 표면의 친수성/구수성 화학적 자극 차이를 미리 패턴화하여 고분자가 원하는 위치에 정렬되도록 유도하는 방식.
2. **지형적 에피택시 (Graphoepitaxy)**: 노광 공정으로 물리적인 미세 트렌치(Trench) 홀 구조를 만든 후, 그 내부에 BCP를 넣어 홀 내부에서 자가 정렬되도록 유도하는 방식.

DSA는 광학 시스템(렌즈, 광원)의 추가적인 비용 지출 없이도 10nm 이하의 극미세 파인 피치 및 콘택트 홀/비아 패턴을 균일하게 대면적으로 형성할 수 있는 우수한 경제성을 지닌다. 특히 기존 노광 장비로 듬성듬성 만든 고피치 패턴 내부를 DSA 고분자가 자가 채움으로써 피치를 3~4배 정밀 조각내는 효과를 발휘한다. 다만, 고분자의 불완전 정렬에 따른 결함 밀도(Defect Density, < 0.01 defects/$cm^2$ 확보 필요) 제어와 BCP 고분자의 열 안정성 확보가 상용화를 가르는 핵심 현업 엔지니어링 지점이다.

## 관계
- 노광 장비 물리적 한계를 극복하기 위해 물리화학적 소재 자기조립을 활용하는 차세대 리소그래피 기술이다.
- 복잡한 [[Multi-Patterning|SAQP/SADP]] 공정 단수를 획기적으로 줄이거나 [[EUV]] 콘택트 홀 노광 수율을 보완하는 라인-스페이스 보완 기술로 거론된다.

## 출처
- [[Macromolecules]]
- [[ACS Nano]]
- [[Imec Research Papers]]
