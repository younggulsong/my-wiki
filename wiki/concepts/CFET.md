---
type: concept
title: CFET
aliases: [Complementary FET, 상보형 전계효과 트랜지스터, 3D Monolithic FET]
domain: [semiconductor]
tags: [소자, 트랜지스터, Sub-2nm, 3D집적]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[GAAFET]]", "[[FinFET]]"]
relates_to: ["[[BSPDN]]", "[[High-NA EUV]]", "[[Hybrid Bonding]]"]
sources: ["[[IEEE IEDM]]", "[[Imec Technology Forum]]"]
---
# CFET

> nFET과 pFET 채널을 단일 수직 칼럼 상에 3차원으로 직접 적층하여 표준 셀 면적을 50% 축소하는 상보형 트랜지스터 아키텍처.

CFET(Complementary Field-Effect Transistor)은 기존 CMOS 회로의 기본 단위인 nFET과 pFET을 평면상에 나란히(Side-by-side) 배치하는 대신, 수직 방향으로 쌓아 올린 3차원 트랜지스터 아키텍처다. [[GAAFET]]이 게이트의 정전기적 제어력 향상을 통한 스케일링에 집중했다면, CFET은 표준 셀(Standard Cell) 레벨의 실효 풋프린트를 물리적으로 반토막 내는 3차원 공간 효율화에 집중한다. 이를 통해 1.5nm 이하의 극미세 노드에서 데드엔드에 도달하는 2D 수평 스케일링 이슈를 정면으로 돌파한다.

CFET 구동 및 구현 방식은 제조 공정에 따라 모놀리식(Monolithic CFET)과 시퀀셜/반도체 본딩 기반(Sequential CFET)으로 나뉜다. 모놀리식 CFET은 단일 웨이퍼 상에서 Si/SiGe 이종 에피텍시 기술을 통해 하부 및 상부 채널층을 연속 성장을 시킨 뒤 에칭과 공정을 진행한다. 공정이 지극히 복잡하고 하부 소자의 열 이력(Thermal Budget)을 낮게 유지해야 하는 고난도 공정 챌린지가 존재한다. 반면 시퀀셜 CFET은 하부 nFET(또는 pFET)을 완제품 형태로 형성한 후, 별도의 수평 절연 웨이퍼를 [[Hybrid Bonding|저온 본딩]] 기술로 결합하여 상부 pFET을 형성하는 방식이다. 공정 독립성은 높으나 상·하부 간 초미세 어라인먼트(Alignment Error < 5nm)와 인터커넥트 연결성 확보가 핵심 변수다.

CFET 아키텍처 도입 시 기생 커패시터 감소와 3D 노드 간 최단 거리 인터커넥션이 가능해져 셀 속도 향상 및 전력 소모 절감 효율이 극대화된다. 그러나 하부 트랜지스터의 게이트와 드레인 단자에 수직 게이트 전극 및 수직 콘택트(Vertical Via / Contact)를 균일하게 형성해야 하므로 식각 종횡비(Aspect Ratio)가 매우 커지며, 이는 [[HAR Etching|고종횡비 식각]] 기술과 극한의 [[High-NA EUV]] 패턴 패키징 제어를 필요로 한다. 더불어 차세대 전력 공급망인 [[BSPDN]]과의 통합은 CFET 표준 셀의 하부 및 상부 배선 낭비를 완전 제거하는 필수 병행 조건으로 평가받는다.

## 관계
- [[GAAFET]] 기술을 3차원 수직 방향으로 확장한 차세대 미세 공정 소자 아키텍처다.
- [[BSPDN]]과 수직으로 조합될 때 셀 내부의 라우팅 병목을 해소하고 최고의 전력 밀도를 확보한다.
- 모놀리식/시퀀셜 결합 과정에서 [[Hybrid Bonding]] 기술이 3D 웨이퍼 집적의 핵심 열쇠로 작용한다.

## 출처
- [[IEEE IEDM]]
- [[Imec Technology Forum]]
