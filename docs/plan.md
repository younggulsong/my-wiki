# 구현 / 롤아웃 계획

이 위키를 실제로 쓰기 시작하고 키워가는 단계별 계획. 규칙 자체는 `../WIKI_GUIDE.md`가 단일 진실 소스이며, 이 문서는 *어떻게 굴릴지*를 다룬다.

## 현재 상태 (완료)

- `WIKI_GUIDE.md` (§1~§12) — 스키마·규칙·워크플로 확정.
- 디렉토리 스켈레톤: `raw/{papers,conversations,articles,code-notes,assets}/`, `wiki/{concepts,sources,moc}/`.
- `wiki/index.md`·`wiki/log.md` 초기 파일.
- 6개 도메인 MOC: AI / Semiconductor / Automation / Physics / Investing / Art.
- 설정 스텁: `CLAUDE.md`·`AGENTS.md`·`GEMINI.md` → `WIKI_GUIDE.md`.
- git 저장소.

## Phase 1 — 손으로 쓰기 시작 (지금)

목표: 워크플로를 몸에 익히고 규칙을 실전 검증한다.

1. **Obsidian 설정**
   - Obsidian에서 이 저장소 폴더를 vault로 연다(또는 `wiki/`만 vault로).
   - 커뮤니티 플러그인 **Dataview** 설치·활성화 (MOC 자동 목록용).
   - 그래프 뷰를 열어 노드가 쌓이는 걸 관찰한다.
2. **첫 ingest (논문 1편)**
   - PDF를 `raw/papers/`에 넣는다.
   - LLM 에이전트(이 저장소에서 Claude Code 등)에게 "이 논문 ingest 해줘"라고 한다.
   - `WIKI_GUIDE.md` §8 흐름대로: 읽기 → takeaway 논의 → 개념 노트 → 소스 노트 → index/log 갱신.
3. **첫 대화 ingest (수동)**
   - Claude/Gemini/Codex 대화를 `raw/conversations/`에 붙여넣고 ingest.
4. **2~3주 굴린 뒤 회고**
   - 규칙이 불편하면 `WIKI_GUIDE.md`를 함께 고친다(가이드는 진화한다).
   - 첫 **Lint** 실행(§10): 고아·누락 개념 점검.

## Phase 2 — 도구 보강 (위키가 커지면)

신호: 노트 수십~수백 개, `index.md` 스캔만으로 검색이 답답해질 때.

- **검색 도구 도입**: qmd 등 로컬 마크다운 검색(BM25/벡터). CLI + MCP. 도입 시 `WIKI_GUIDE.md` §11에 사용법 추가.
- **대화 자동 추출**: `automation-spec.md`의 3단계 파이프라인 구현 검토.

## Phase 3 — 선택적 확장 (필요할 때만)

- 이미지 임베딩 워크플로(현재는 링크 첨부만).
- Marp 슬라이드 출력.
- 관계 쿼리가 필수가 되면 frontmatter 관계 필드 → Neo4j property graph 승격(`WIKI_GUIDE.md` §2 참고).

## 운영 리듬 (정착 후)

- **Ingest**: 소스가 생길 때마다 대화형으로 한 건씩(§8).
- **Query**: 질문 → 답변 → 가치 있으면 노트로 되먹임(§9).
- **Lint**: 2~4주에 한 번 건강검진(§10).
