# 진행 상황 — WIKI_GUIDE.md 협업 작성

> 이 파일은 세션 간 재개용 체크포인트다. WIKI_GUIDE.md를 사용자와 한 규칙씩 협의하며 작성 중이다.

## 작업 방식
사용자와 **한 규칙씩** 정한다: 구체 예시·선택지를 보여주고 → 사용자가 고르면 → 그 결정을 `WIKI_GUIDE.md`에 새겨 넣는다. 일방적으로 쓰지 않는다.

## 확정된 결정 (WIKI_GUIDE.md에 반영 완료)
- **언어**: 본문 한국어, 표제어/링크는 분야 표준 용어(기술·학술은 영어), 한·영 대응어는 aliases.
- **도메인 조직**: 평면 구조 + frontmatter `domain`/`tags` (폴더 분리 안 함).
- **정리 철학**: 원자적(Evergreen) 개념 노트 + MOC. 나무위키형 아님. 자기충족성 원칙.
- **개념 노트(§3)**: 하이브리드 = 자기충족적 산문 + `## 관계` + `## 출처`. 리드 정의(blockquote) 필수.
- **표제어/파일명/링크/dedup(§4)**: 영어 표제어 우선(분야 표준), 파일명=제목=링크 일치, 정규화 이름이 유일 키, 변형은 aliases로 흡수.
- **소스 노트(§5)**: 얇은 포인터(서지+takeaway 3~5줄+갱신 개념 링크). 지식 중복 금지. source_type별 변형 필드.
- **그래프 백엔드**: Obsidian 단독 + 경량 보강(frontmatter 관계 필드 + Dataview). Neo4j 승격 경로만 열어둠.
- **설정 파일**: 중립 WIKI_GUIDE.md(본문) + CLAUDE.md/AGENTS.md/GEMINI.md 스텁.
- **이미지·Marp·대화 자동추출**: 범위 밖(스펙/별도 계획).

## WIKI_GUIDE.md 본문 — 완성 (§1~§12)
§6 MOC(큐레이션+Dataview 보조), §7 index(머티리얼라이즈드)·log, §8 ingest(대화형 한 건씩), §9 Query(제안 후 확인 되먹임), §10 Lint, §11 도구별 차이, §12 체크리스트까지 모두 확정·작성 완료.

## 스캐폴딩 — 완료
- 디렉토리: `raw/{papers,conversations,articles,code-notes,assets}/`, `wiki/{concepts,sources,moc}/`.
- `wiki/index.md`·`wiki/log.md` 초기 파일.
- 6개 도메인 MOC: AI / Semiconductor / Automation / Physics / Investing / Art.
- 설정 스텁: `CLAUDE.md`·`AGENTS.md`·`GEMINI.md` → `WIKI_GUIDE.md`.
- docs: `plan.md`·`conventions.md`·`automation-spec.md`.

## 상태 — 초기 구축 완료
- 전부 작성: 설계 스펙, `WIKI_GUIDE.md`(§1~§12), 스캐폴딩 전체.
- **다음 실제 작업은 Phase 1(`docs/plan.md`)**: Obsidian에서 vault 열기 + Dataview 설치 → 첫 소스 ingest.
- 규칙은 실전에서 불편하면 `WIKI_GUIDE.md`를 함께 고친다(가이드는 진화).
