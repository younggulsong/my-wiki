---
type: moc
title: Semiconductor — MOC
domain: [semiconductor]
created: 2026-06-27
updated: 2026-07-05
---
# Semiconductor — MOC

반도체 도메인의 종합 지도. 기초 물리학 및 소자 물리부터 최선단 공정(Sub-2nm), 차세대 메모리, 첨단 패키징(Advanced Packaging)까지 현업 엔지니어 및 대학원 연구 수준의 체계적 서사를 제공한다. (규칙: [[WIKI_GUIDE|WIKI_GUIDE.md]] §6)

## 읽는 길 (핵심 줄기)

### 1. 소자 스케일링 & 차세대 트랜지스터 (Device Scaling & Next-Gen Transistors)
- 스케일링 한계 및 소자 물리: [[MOSFET]] → [[Short-Channel Effects]] → [[DIBL]] → [[Subthreshold Swing]]
- 3차원 채널 구조 혁신: [[FinFET]] → [[GAAFET]] → [[CFET]]
- 신소재 & 급경사 소자: [[2D Materials]] → [[TFET]] → [[FeFET]]

### 2. 선단 미세 공정 & 패턴화 (Advanced Lithography & Process Technology)
- 노광 및 패턴 형성: [[EUV]] → [[High-NA EUV]] → [[Multi-Patterning]] → [[DSA]]
- 원자층 공정 & 식각: [[ALD]] → [[ALE]] → [[HAR Etching]]
- 배선 및 전력 전달: [[HKMG]] → [[Ruthenium Interconnect]] → [[BSPDN]]

### 3. 차세대 메모리 아키텍처 (Advanced Memory Architectures)
- 고성능 메모리 & 패키징 결합: [[DRAM]] → [[3D DRAM]] → [[HBM]] → [[HBM4]]
- 초고밀도 초전력 비휘발성 메모리: [[3D NAND]] → [[STT-MRAM]] → [[ReRAM]] → [[CXL]]

### 4. 첨단 패키징 & 이종 집적 (Advanced Packaging & Heterogeneous Integration)
- 2.5D/3D 이종 집적: [[Silicon Interposer]] → [[CoWoS]] → [[Foveros]]
- 초고밀도 인터커넥트: [[Hybrid Bonding]] → [[UCIe]] → [[Glass Substrate]] ➔ [[AI Co-Physics]] (다중 물리 시뮬레이션 가속)


## 전체 개념 (자동)
```dataview
TABLE updated, tags
FROM "wiki/concepts"
WHERE contains(domain, "semiconductor")
SORT updated DESC
```

## 최근 갱신 (자동)
```dataview
LIST
FROM "wiki/concepts"
WHERE contains(domain, "semiconductor")
SORT updated DESC
LIMIT 10
```
