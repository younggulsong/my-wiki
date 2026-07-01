# 컨벤션 치트시트 (템플릿 모음)

복사용 템플릿 빠른 참조. **규칙의 단일 진실 소스는 `../WIKI_GUIDE.md`**다 — 충돌 시 가이드가 우선. 이 파일은 손이 빨리 가게 하는 요약일 뿐이다.

## 개념 노트 (`wiki/concepts/<Title>.md`) — §3

```markdown
---
type: concept
title: Title                      # 분야 표준 용어. 영어가 표준이면 영어
aliases: [한국어 대응어, 약어, 변형]
domain: [ai]                      # ai|semiconductor|automation|physics|art|healthcare (복수 가능)
tags: [태그1, 태그2]
created: YYYY-MM-DD
updated: YYYY-MM-DD
builds_on: ["[[선행 개념]]"]       # 관계 필드 — 해당될 때만
relates_to: []
contradicts: []
sources: ["[[소스 노트]]"]
---
# Title

> 한 줄 정의. "무엇인지" 한 문장.

자기충족적 산문(한국어). 왜/어떻게. 개념은 [[링크]].

## 관계
- 연결의 의미를 문장으로.

## 출처
- [[소스 노트]]
```

## 소스 노트 (`wiki/sources/<Title>.md`) — §5 · 얇은 포인터

```markdown
---
type: source
title: 소스 제목
source_type: paper                # paper|conversation|article|code
authors: [저자]                    # paper
year: 2026                        # paper
# conversation: agent, date  |  article: author, url  |  code: repo, commit
source_ref: raw/papers/파일.pdf
domain: [ai]
tags: []
created: YYYY-MM-DD
updated: YYYY-MM-DD
concepts: ["[[개념A]]", "[[개념B]]"]
---
# 소스 제목

> 한 줄 출처 설명.

## 핵심 takeaway
- 3~5줄.

## 갱신한 개념
- [[개념A]] (신규) · [[개념B]] (보강)

## 메모
- ...
```

## MOC (`wiki/moc/<Domain> — MOC.md`) — §6

읽는 길(손) + Dataview 자동 목록. 6개 도메인 MOC는 이미 생성됨.

## index.md — §7.1
머티리얼라이즈드 카탈로그. `[[링크]] — 한 줄 요약`, 도메인별 그룹. ingest마다 갱신. **Dataview 금지.**

## log.md — §7.2
`## [YYYY-MM-DD] <op> | <제목>` (`op ∈ ingest|query|lint`).

## 빠른 규칙
- 파일명 = 제목 = 링크 (일치).
- dedup: 만들기 전 기존 노트·index·aliases 확인.
- 한 노트 한 개념(넘치면 분할).
- `raw/`는 읽기만.
