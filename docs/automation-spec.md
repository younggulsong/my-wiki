# 자동화 스펙 — LLM 대화 자동 추출 (향후)

상태: **스펙만. 미구현.** Phase 2(`plan.md`)에서 도입 검토.

현재 LLM 대화 ingest는 수동이다(`WIKI_GUIDE.md` §8.2). 대화량이 많아지면 이 3단계 파이프라인으로 자동화한다. 이전 설계 대화에서 도출한 **역할 분리 원칙**을 따른다.

## 핵심 원칙: LLM은 추출, 코드는 머티리얼라이즈

> **LLM은 비결정적**이라 개념·관계 *추출*에 강하지만 파일 I/O·중복 제거엔 불안정하다. **코드는 결정적**이라 파일 쓰기·dedup에 안정적이다. 둘을 섞지 않는다.

- LLM 담당: 트랜스크립트 → 구조화 JSON(개념·관계·요약).
- 코드 담당: JSON → 마크다운 파일 쓰기, dedup, 링크 정합성, index/log 갱신.

## 3단계 파이프라인

### 1. Capture (캡처)
- Claude/Gemini/Codex 대화를 raw store에 적재.
- 소스: 로컬 세션 로그(`~/.claude` 등) 또는 export 파일 또는 API 래퍼.
- 저장: `raw/conversations/`에 세션 단위로(원본 보존, JSONL/MD). `session_id`·`timestamp`·`agent`만 챙기면 충분.

### 2. Extract (추출) — LLM
- 세션 종료 시(또는 배치/cron) 트랜스크립트를 LLM에 넘겨 **구조화 JSON**을 받는다:

```json
{
  "session_id": "...",
  "agent": "claude",
  "date": "2026-06-27",
  "summary": "한 줄 요약",
  "concepts": [
    {"title": "Transformer", "domain": ["ai"],
     "note": "이 대화에서 다룬 핵심 내용(자기충족적 산문 후보)",
     "status": "new | update"}
  ],
  "relations": [
    {"from": "GPT", "type": "builds_on", "to": "Transformer"}
  ]
}
```

- 추출만 한다. 파일은 건드리지 않는다.

### 3. Materialize (머티리얼라이즈) — 코드
- JSON을 받아 **결정적 코드**가 처리:
  1. **dedup**: 정규화된 표제어(파일명)를 키로 기존 노트 조회(`WIKI_GUIDE.md` §4.5). 있으면 새 파일 금지 → 기존 노트에 내용·링크 append, 변형은 `aliases`에.
  2. 개념 노트 생성/갱신(§3 템플릿), 관계 필드 반영.
  3. `source_type: conversation` 소스 노트 생성(양방향 링크).
  4. `index.md` 갱신, `log.md`에 `## [날짜] ingest | <세션>` append.

## 휴먼 인 더 루프

- 기본은 자동 적용이 아니라 **diff 제안 → 사용자 확인**(대화형 한 건씩 기조, §8). 신뢰가 쌓이면 배치 자동화로 완화.
- 대화는 한쪽이 LLM이므로, 추출 시 *주장*과 *확인된 사실*을 구분해 표기한다.

## 미해결 / 결정 보류

- 로컬 세션 로그 포맷별 파서(에이전트마다 다름) — 구현 시 결정.
- 트리거: 수동 명령 vs cron vs 세션 훅.
- 구현 언어/위치: 작은 스크립트로 시작(코드는 `tools/` 같은 곳, 위키 밖).
