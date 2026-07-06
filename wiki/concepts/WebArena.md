---
type: concept
title: WebArena
aliases: [웹아레나, WebArena 벤치마크]
domain: [ai, dataset]
tags: [데이터셋, 에이전트, 벤치마크, 평가, 웹오퍼레이션]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) From Large AI Models to Agentic AI]]", "[[(2026) Exploring Agentic Visual Analytics]]"]
---
# WebArena

> 카네기멜론 대학교(CMU) 연구진 등이 자율 웹 오퍼레이팅 에이전트의 실생활 웹 환경 제어 성능을 정밀 평가하기 위해 가상 샌드박스로 구축한 인터랙티브 웹 조작 벤치마크 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 대형 언어 모델 기반 에이전트가 고립된 단순 코드 실행([[HumanEval]]) 수준을 탈피하여, 실제 인간이 매일 사용하는 복잡한 인터넷 웹 환경 속에서 **자연어 의도(Intent)를 입력받아 계정 로그인, 정보 탐색, 글 쓰기, 상품 장바구니 추가 및 구매 완결 등 다단계 자율 조작 흐름([[Tool Use]])**을 실제로 완수할 수 있는지 성공률(Success Rate)로 검증하는 것입니다.
* **역사적 배경**: CMU 연구진이 2023년 말 릴리즈하였으며, 브라우저 환경을 제어하는 인공지능 에이전트의 지능적 한계를 테스트하는 최고 난이도 환경으로 공인되어 쓰이고 있습니다.
* **배포 라이선스**: MIT 라이선스 하에 배포되며, 자율 실행용 도커 컴포즈(Docker Compose) 인프라 스크립트가 공개되어 있습니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: 에이전트가 실제 동작할 수 있는 4대 실무 웹 어플리케이션(전자상거래 쇼핑몰, Reddit 스타일 소셜 포럼, GitLab 유사 코드 저장소, 지도/위치 웹뷰)의 독자적 호스팅 샌드박스 환경으로 구성되며, 총 812개의 고도화된 평가 시나리오(Tasks)가 지정되어 있습니다.
* **평가 메커니즘**: 에이전트는 Selenium이나 Playwright 브라우저 API를 활용하여 마우스 클릭, 텍스트 타이핑, 스크롤링 등의 자율 행위를 가동합니다. 평가는 단순히 중간 코드를 확인하는 것이 아니라, 액션 수행 후 **웹서버 데이터베이스의 최종 상태 변화(State-effect validation)**와 **에이전트가 렌더링해 낸 최종 정보(Visual/Text oracle)**의 일치 여부를 대조 평가합니다.
* **물리적 데이터 필드**: `task_id`, `intent` (자연어 명령어), `start_url`, `require_login` (로그인 필요성 여부), `evaluation_rules` (성공 요건 검증 규칙 세트)의 JSON 구조.

### 3. 데이터 예시 (Data Example Snippet)
WebArena의 쇼핑몰 장바구니 가격 비교 시나리오의 JSON 인스턴스 예시 스니펫입니다:

```json
{
  "task_id": "shopping_cart_compare_023",
  "intent": "쇼핑몰에서 40달러 미만의 녹색 가죽 의자를 검색해서 장바구니에 담고 결제 화면까지 이동해라.",
  "start_url": "http://webarena-shopping.local/home",
  "sites": ["shopping"],
  "require_login": true,
  "evaluation_rules": {
    "type": "database_state",
    "target_table": "user_carts",
    "expected_entry": {
      "item_color": "green",
      "max_price": 40.00,
      "current_page": "checkout/step_three"
    }
  }
}
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **극악의 가상 인프라 구축 비용**: 에이전트가 실제 서버 데이터베이스를 조작해야 하므로 GitLab, Reddit 등 4개 서버 인프라를 평가 기기 내에 Docker로 독립 호스팅해야 합니다. 이를 위해 최소 64GB RAM 이상급 고성능 서버 리소스를 요구하며, 네트워크 포트 바인딩 및 컨테이너 충돌로 평가 셋업 난이도가 상상을 초월합니다.
* **비결정성(Non-determinism)으로 인한 오폭**: 에이전트의 액션 도중 웹페이지 렌더링 지연, 세션 타임아웃, 포트 통신 지연 등 가상 하드웨어의 미세 요인으로 인해 에이전트 논리가 맞았더라도 최종 평가 단계에서 가짜 실패(False Negative)를 뱉는 채점 노이즈가 누적되어 있습니다.

## 관계
- [[Model Context Protocol (MCP)]]과 웹 브라우저 조작 [[Tool Use]]를 연동해 자율 오퍼레이팅을 가동하는 실무 [[Agentic AI]] 성능 지표의 절대적 기준선으로 활용됩니다.
- 4대 역할 협조 구조([[Multi-Agent System]])를 통한 계획 분해(Planner)와 자율 피드백 조율 성능 평가에 연계됩니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
- [[(2026) Exploring Agentic Visual Analytics]]
