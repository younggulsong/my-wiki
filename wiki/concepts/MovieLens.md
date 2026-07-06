---
type: concept
title: MovieLens
aliases: [무비렌즈, MovieLens 데이터셋]
domain: [ai, dataset]
tags: [데이터셋, 추천시스템, 협업필터링, 팩터추천]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# MovieLens

> 미네소타 대학교 연구 그룹 GroupLens가 기계학습 기반 추천 알고리즘의 학습 및 비교 검증을 위해 수집하여 배포한 세계 최초·최대의 영화 평점(Rating) 및 사용자 행동 이력 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 기계가 사용자의 과거 소비 성향을 파악하여 취향에 맞는 영화를 순위 매겨 추천해 주는 **추천 시스템(Recommender Systems) 알고리즘(협업 필터링, 행렬 분해, 딥러닝 임베딩 등)**을 훈련하고 벤치마킹하는 것입니다.
* **역사적 배경**: 미네소타 대학교의 GroupLens 연구팀이 추천 엔진 연구의 비일관성을 무너뜨리고 정량적 연구 기준을 수립하기 위해 1997년부터 수십 년간 주기를 나눠 관리 및 배포하고 있습니다.
* **배포 라이선스**: 연구 및 교육 목적으로 무료 다운로드 활용이 제한 없이 허용됩니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: 데이터 볼륨에 따라 `MovieLens 100K`, `1M`, `10M`, `20M`, `32M` 등으로 세부 등급화되어 배포됩니다. 가장 대중적인 `MovieLens 1M` 버전은 6,000명의 사용자가 4,000편의 영화에 남긴 100만 개의 평점 데이터로 이루어집니다.
* **물리적 데이터 포맷**:
  * **평점 파일 (`ratings.csv`)**: 사용자 식별자(`userId`), 영화 식별자(`movieId`), 평점 값(`rating`, 0.5~5.0 범위), 평점 제출 시각(`timestamp`)의 CSV 구조.
  * **영화 파일 (`movies.csv`)**: `movieId`, 영화 제목 및 출시 연도(`title`), 장르 목록(`genres`, 수직선 `|` 구분).
  * **사용자 특성 파일 (`users.csv`)**: 나이, 성별, 직업코드, 우편번호 매핑.

### 3. 데이터 예시 (Data Example Snippet)
MovieLens `ratings.csv` 및 `movies.csv` 파일의 물리적 텍스트 구조 스니펫 예시입니다:

```csv
# ratings.csv
userId,movieId,rating,timestamp
1,31,2.5,1260759144
1,1029,3.0,1260759179
2,10,4.0,835355493

# movies.csv
movieId,title,genres
1,Toy Story (1995),Adventure|Animation|Children|Comedy|Fantasy
2,Jumanji (1995),Adventure|Children|Fantasy
10,GoldenEye (1995),Action|Adventure|Thriller
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **데이터 희소성 (Sparsity)**: 영화 전체 목록 중 개별 사용자가 평점을 매긴 영화 비중은 보통 1% 미만으로, 데이터 매트릭스의 빈칸이 99%가 넘는 극단적인 희소(Sparsity) 문제를 안고 있습니다. 이로 인해 신규 가입 유저나 비인기 영화의 추천 신뢰성이 붕괴하는 '콜드 스타트(Cold Start)' 현상에 취약합니다.
* **정적 피드백 한계**: 사용자가 직접 손으로 클릭해 점수를 매긴 명시적 평점(Explicit Feedback)에 치중되어 있어, 현대 전자상거래나 유튜브 등에서 핵심이 되는 실시간 클릭률(CTR), 체류 시간, 마우스 오버 등 암시적 피드백(Implicit Feedback)을 모사 및 학습하기에는 기하 구조가 너무 정적으로 정형화되어 있습니다.

## 관계
- 넷플릭스 챌린지(Netflix Prize)의 행렬 분해(Matrix Factorization) 이론 수립과 딥러닝 기반 추천 임베딩 팩터([[Factor Investing]] 등에서 활용되는 데이터 스키마 유사도) 연구의 모태가 되었습니다.
- [[Agentic AI]]가 사용자의 대화 패턴과 과거 쿼리 기록을 바탕으로 맞춤형 보고서를 우선 큐레이션해 주는 개인화 메모리 검색 파이프라인 설계에 직접 상속됩니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
