# 개인 LLM 지식 위키 — 설계 스펙

작성일: 2026-06-26
상태: 설계 확정 (구현 계획 대기)

## 1. 목적

Karpathy의 "LLM Wiki" 패턴(`llm_wiki_karpathy.md`)을 개인용으로 구체화한다.
핵심은 RAG처럼 매 질문마다 원본에서 지식을 재발견하는 것이 아니라, **LLM이 점진적으로 쌓고 유지하는 영구적·복리적(compounding) 마크다운 위키**를 만드는 것이다.

- 사람의 역할: 소스 큐레이션, 탐색, 좋은 질문.
- LLM의 역할: 요약, 교차참조, 파일링, 부기(bookkeeping) 등 유지보수 전부.
- 뷰 레이어: Obsidian (그래프 뷰로 지식의 형태를 관찰).
- 스타일: 나무위키처럼 **키워드(표제어) 페이지가 서로 링크로 이어지는** 형태.

대상 도메인(초기): AI, 반도체, 자동화 시스템, 물리학, 예술, 헬스케어. 관심사에 따라 재조정 가능해야 한다.

## 2. 확정된 설계 결정

| 항목 | 결정 | 근거 |
|---|---|---|
| 위키 언어 | 한국어 본문 + 기술용어 영어 병기 (예: `트랜스포머(Transformer)`) | 나무위키 스타일, 용어 검색성 |
| 도메인 조직 | 평면 구조 — 폴더 분리 없이 frontmatter `domain` + `tags` | 관심사 재조정 시 파일 이동 불필요 |
| 페이지 모델 | 지식 페이지(영구) + 소스 요약 페이지(중요 소스만, 선택) 분리 | 출처 추적 명확 + 중복 최소화 |
| 그래프 백엔드 | Obsidian 단독 + 경량 보강 (frontmatter 관계 필드 + Dataview) | 인프라 0, git 완결. Neo4j 승격 경로만 열어둠 |
| Obsidian 기능 | 그래프 최적화 + MOC, Dataview frontmatter 스키마 | |
| 대화 수집 | 지금은 수동, 자동 추출은 스펙만 문서화 | 복잡도 통제, 점진 도입 |
| 설정 파일 | 중립 `WIKI_GUIDE.md`(본문) + `CLAUDE.md`/`AGENTS.md`/`GEMINI.md` 스텁 | 도구 이식성, 단일 진실 소스 |
| 이미지·Marp | 이번 범위 밖. 이미지는 링크 첨부, 별도 계획 | YAGNI |
| 산출물 | 문서(가이드+docs) + 디렉토리 스켈레톤 | 사용자 요청 범위 |

## 3. 아키텍처 (3 레이어)

1. **`raw/`** — 불변 원본 소스. 논문 PDF, LLM 대화 export, 클리핑한 글, 코드/git 노트, 이미지 등. LLM은 읽기만 하고 절대 수정하지 않는다. 진실의 원천.
2. **`wiki/`** — LLM이 전적으로 소유하는 마크다운 디렉토리. 지식 페이지, 소스 페이지, MOC, `index.md`, `log.md`. LLM이 생성·갱신·교차참조·일관성 유지.
3. **`WIKI_GUIDE.md` (+ 에이전트 스텁)** — 위키 구조·규칙·워크플로를 규정하는 스키마 문서. LLM을 "규율 있는 위키 관리자"로 만드는 핵심 설정. 사용자와 LLM이 함께 진화시킨다.

### 에이전트 이식성

위키는 마크다운+`[[링크]]`라 이미 100% 도구 중립이다. 유일한 도구 종속 요소는 **에이전트가 자동으로 읽는 설정 파일 이름**뿐:

- `CLAUDE.md` (Claude Code), `AGENTS.md` (Codex), `GEMINI.md` (Gemini CLI)
- 세 파일은 모두 "이 저장소는 LLM 관리 지식 위키다. `./WIKI_GUIDE.md`를 읽고 그대로 따르라"는 **얇은 스텁**.
- 실제 규칙은 `WIKI_GUIDE.md` 한 곳에만 존재(단일 진실 소스, drift 방지).

도구별 미세 차이는 `WIKI_GUIDE.md`에 명시:
- PDF: Claude Code는 네이티브로 읽지만, Codex/Gemini는 텍스트 추출 단계가 필요할 수 있음 → "PDF는 필요 시 텍스트 변환 후 ingest" 규칙으로 흡수.
- 자동화 스크립트: 추출 LLM은 무엇이든 가능(아래 역할 분리 원칙).

## 4. 디렉토리 스켈레톤

```
my_wiki/
├── WIKI_GUIDE.md              # [핵심] 도구 중립 위키 스키마·규칙·워크플로 (단일 진실 소스)
├── CLAUDE.md                  # 스텁 → WIKI_GUIDE.md
├── AGENTS.md                  # 스텁 → WIKI_GUIDE.md (Codex)
├── GEMINI.md                  # 스텁 → WIKI_GUIDE.md (Gemini CLI)
├── llm_wiki_karpathy.md       # 참고: 원본 패턴
├── docs/
│   ├── plan.md                # 상세 구현/롤아웃 계획
│   ├── conventions.md         # 페이지 템플릿·frontmatter·명명·dedup 규칙 상세 레퍼런스
│   └── automation-spec.md     # 대화 자동 추출 (Capture→Extract→Materialize) 향후 스펙
├── raw/                       # 불변 원본
│   ├── papers/                # 논문 PDF / 변환 텍스트
│   ├── conversations/         # LLM 대화 export / 붙여넣기
│   ├── articles/              # 클리핑한 웹 글
│   ├── code-notes/            # 코드 / git diff / 커밋 로그
│   └── assets/                # 이미지 등 첨부 (링크로만 참조)
└── wiki/                      # LLM 소유
    ├── index.md               # 전체 카탈로그 (카테고리별 링크 + 한 줄 요약)
    ├── log.md                 # 시간순 append-only 로그
    ├── concepts/              # 지식/키워드 페이지 (나무위키 스타일)
    ├── sources/               # 소스 요약 페이지 (선택)
    └── moc/                   # 도메인별 지도 (Map of Content)
```

> 폴더는 **페이지 타입**별로만 나눈다(concepts/sources/moc). **도메인은 폴더가 아니라 frontmatter `domain`**으로 분류 → 관심사가 바뀌어도 태그만 조정.

## 5. Frontmatter 스키마 (Dataview 호환)

### concept 페이지
```yaml
---
type: concept
title: 트랜스포머(Transformer)
aliases: [Transformer, 트랜스포머]
domain: [ai]                      # ai/semiconductor/automation/physics/art/healthcare (복수 가능)
tags: [딥러닝, 아키텍처]
created: 2026-06-26
updated: 2026-06-26
# 경량 관계 필드 (선택, 나중에 Neo4j property graph로 승격 가능):
part_of: ["[[시퀀스 모델]]"]
builds_on: ["[[어텐션(Attention)]]"]
relates_to: []
contradicts: []
sources: ["[[Attention Is All You Need]]"]   # 이 개념을 뒷받침하는 소스 페이지
---
```

### source 페이지
```yaml
---
type: source
title: Attention Is All You Need
source_type: paper                # paper | conversation | article | code
source_ref: raw/papers/attention-is-all-you-need.pdf
domain: [ai]
tags: [트랜스포머, 어텐션]
created: 2026-06-26
updated: 2026-06-26
concepts: ["[[트랜스포머(Transformer)]]", "[[어텐션(Attention)]]"]  # 이 소스가 갱신한 개념들
---
```

### moc 페이지
```yaml
---
type: moc
title: AI — MOC
domain: [ai]
created: 2026-06-26
updated: 2026-06-26
---
```

## 6. 페이지 모델 (나무위키 + 카르파시)

- **concept 페이지 (지식/키워드 페이지)**: 영구적이고 계속 성장. 나무위키처럼 표제어 하나당 한 페이지. 권장 섹션: `## 개요`, `## 핵심 내용`, `## 관계`(연결 개념 서술), `## 출처`. 본문에서 `[[다른 표제어]]`로 자유롭게 링크.
- **source 페이지 (선택)**: 중요한 논문·대화·글·코드마다. 출처를 고정하고 핵심 takeaway를 정리하며, 이 소스가 갱신한 concept 페이지들을 역링크. 가벼운 자료는 source 페이지 없이 로그/개념 인용으로만 처리.
- **MOC (Map of Content)**: 도메인별 허브 페이지. Dataview로 해당 도메인 개념을 동적 나열 + 수동 큐레이션.
- **index.md**: 콘텐츠 지향 카탈로그. 모든 페이지를 링크+한 줄 요약으로. ingest마다 갱신. 질의 시 먼저 읽고 드릴다운.
- **log.md**: 시간순 append-only. 각 항목 일관 접두사 `## [YYYY-MM-DD] <op> | <title>` (op = ingest/query/lint) → `grep "^## \[" log.md | tail -5`로 파싱 가능.

## 7. 핵심 원칙 (이전 Claude 대화에서 채택)

- **dedup**: 파일명 = 정규화된 표제어(canonical title). 같은 개념이 재등장하면 새 파일을 만들지 않고 기존 페이지에 내용/링크를 append. 변형 표기는 `aliases`로 흡수. 그래프 중복 폭발 방지.
- **자동화 역할 분리** (향후 대화 자동 수집): *LLM은 개념·엔티티·관계를 구조화 JSON으로 추출만 하고, 실제 파일 쓰기와 dedup은 결정론적 코드가 담당*. 파일 I/O와 중복 제거는 코드가 안정적. → `docs/automation-spec.md`에 문서화.
- **관계 의미 표현**: Obsidian 그래프는 링크에 타입/속성을 못 싣는 단순 링크 그래프다. 따라서 관계의 "의미"는 (1) 본문 문장, (2) frontmatter 관계 필드(`part_of`/`builds_on`/`relates_to`/`contradicts`)로 표현하고 Dataview로 약한 쿼리를 보강한다. 정말 필요해지면 이 필드들을 Neo4j property graph로 승격할 수 있다(지금은 짓지 않음).

## 8. 수집(Ingest) 워크플로

1. **논문**: PDF를 `raw/papers/`에 → LLM이 읽고(필요 시 텍스트 변환) 핵심 논의 → source 페이지 작성 → 관련 concept 페이지 생성/갱신 → `index.md`·`log.md` 갱신. 단일 소스가 10~15개 페이지를 건드릴 수 있음.
2. **LLM 대화(현재 수동)**: 대화를 `raw/conversations/`에 붙여넣기/export → 개념·관계 추출 → concept 페이지 갱신 + (선택) conversation source 페이지(“등장 대화” 역링크 포함) → index/log 갱신. 자동화는 스펙만(`automation-spec.md`).
3. **코드/git 이력**: diff나 `git log`를 `raw/code-notes/`에 → LLM이 프로젝트/개념 페이지로 요약 → 관련 개념 링크.

## 9. 운영: Ingest / Query / Lint

- **Ingest**: 위 워크플로. 사용자는 한 번에 하나씩 올리며 요약·갱신을 검토·지시(권장). 배치도 가능.
- **Query**: 위키에 질문 → 관련 페이지 검색·종합·인용. **좋은 답변은 새 페이지로 위키에 되먹임**(filed back)하여 탐색이 복리로 쌓이게 함.
- **Lint**: 주기적 건강검진 — 페이지 간 모순, 낡은 주장, 고아 페이지(inbound 링크 없음), 페이지 없는 중요 개념, 누락 교차참조, 웹 검색으로 메울 데이터 공백. 새 질문·소스 제안.

## 10. 명시적 범위 밖 (별도 계획)

- 이미지 임베딩 워크플로 (현재 이미지는 링크 첨부만).
- Marp 슬라이드 출력.
- 대화 자동 추출 **구현** (스펙만 `automation-spec.md`).
- Neo4j property graph (frontmatter 관계 필드로 승격 경로만 확보).
- 별도 검색 CLI/qmd (초기엔 `index.md`로 충분, 규모 커지면 도입).

## 11. 이번 작업 산출물

1. `WIKI_GUIDE.md` — 도구 중립 디자인 가이드 + 스키마 + 규칙 + 워크플로.
2. `CLAUDE.md` / `AGENTS.md` / `GEMINI.md` — `WIKI_GUIDE.md`를 가리키는 얇은 스텁.
3. `docs/plan.md` — 상세 구현/롤아웃 계획.
4. `docs/conventions.md` — 페이지 템플릿·frontmatter·명명·dedup 상세 레퍼런스.
5. `docs/automation-spec.md` — 대화 자동 추출 향후 스펙(3단계).
6. 디렉토리 스켈레톤 + `wiki/index.md`·`wiki/log.md` 초기 파일 + 6개 도메인 MOC + 페이지 템플릿(예시 1~2개).
7. git 저장소(`git init`) — 버전 관리.

## 12. 성공 기준

- 새 세션의 어떤 에이전트(Claude/Codex/Gemini)든 설정 스텁만 읽으면 `WIKI_GUIDE.md`로 안내되어 동일한 규칙으로 위키를 유지할 수 있다.
- Obsidian에서 `wiki/`를 vault로 열면 그래프 뷰·MOC·Dataview가 동작한다.
- 논문/대화/코드 3가지 소스를 각각의 워크플로로 ingest할 수 있고, 결과가 index/log에 기록된다.
- 도메인 재조정이 파일 이동 없이 frontmatter 수정만으로 가능하다.
