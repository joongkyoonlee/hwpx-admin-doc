# hwpx-admin-doc

**행정안전부 「AI 시대 행정문서 작성 가이드라인」에 맞는 한글(HWPX) 보고서를 자동으로 만들어 주는 Agent Skill**

이 스킬을 설치한 AI 에이전트는 계획(안)·보고서·검토자료·교육계획·공문을 행정안전부가 정한
표준 서식과 문장 규칙에 맞춰 작성하고, 한글(HWP)에서 그대로 열리는 `.hwpx` 파일로 산출한다.
서식은 상상해서 만든 것이 아니라 **행정안전부가 배포한 실제 표준 예시문서에서 추출**했다.

```bash
npx skills add joongkyoonlee/hwpx-admin-doc
```

---

## 무엇을 해결하는가

2025년 한국행정연구원 조사에 따르면 공무원 1인당 하루 평균 약 76분이 불필요한 문서작업에
소모된다. 행정안전부가 「AI 시대 행정문서 작성 가이드라인」을 마련한 배경이다. 핵심은
**사람과 AI가 동시에 읽을 수 있는 문서**를 쓰자는 것인데, 실무에서는 두 가지가 걸린다.

첫째, 규칙을 알아도 매번 지키기 번거롭다. 서술식 전환, 요약 배치, 항목기호 위계, 자간·장평,
표 병합 금지를 문서마다 손으로 챙겨야 한다. 둘째, 규칙을 지켜도 **한글 파일로 만드는 순간**
서식이 어긋난다. 함초롬바탕 15pt, 줄간격 150%, 문단 위 10pt를 매번 설정해야 하고,
`□ ○ - ·`를 한글의 자동 문단번호 기능으로 넣으면 가이드라인 위반이 된다.

이 스킬은 두 문제를 함께 처리한다. 에이전트가 규칙에 맞는 원고를 쓰고, 동봉된 변환기가
가이드라인 서식이 이미 반영된 템플릿 위에 그 원고를 얹어 HWPX를 만든다.

---

## 설치

### 방법 1 — skills.sh CLI (권장)

가장 간단하다. 별도 등록 절차 없이 GitHub에서 바로 내려받아 설치한다.

```bash
# 현재 프로젝트에 설치
npx skills add joongkyoonlee/hwpx-admin-doc

# 사용자 전역으로 설치 (어느 폴더에서든 쓰려면)
npx skills add joongkyoonlee/hwpx-admin-doc --global

# 특정 에이전트 지정 (claude-code, cursor, codex, gemini-cli 등)
npx skills add joongkyoonlee/hwpx-admin-doc --agent claude-code
```

설치되면 `.claude/skills/hwpx-admin-doc/`(또는 각 에이전트의 스킬 폴더)에 들어간다.
[skills.sh](https://skills.sh)는 Claude Code, Cursor, GitHub Copilot, Codex, Gemini CLI 등
70종 이상의 에이전트를 지원한다.

### 방법 2 — git clone

에이전트의 스킬 폴더에 직접 복제한다.

```bash
# Claude Code — 사용자 전역
git clone https://github.com/joongkyoonlee/hwpx-admin-doc.git \
  ~/.claude/skills/hwpx-admin-doc

# Claude Code — 특정 프로젝트에만
git clone https://github.com/joongkyoonlee/hwpx-admin-doc.git \
  .claude/skills/hwpx-admin-doc
```

Windows PowerShell:

```powershell
git clone https://github.com/joongkyoonlee/hwpx-admin-doc.git `
  "$HOME\.claude\skills\hwpx-admin-doc"
```

나중에 갱신할 때는 해당 폴더에서 `git pull` 한 줄이면 된다.

### 방법 3 — ZIP 직접 다운로드

git 없이 쓰려면 GitHub 페이지에서 내려받는다.

1. https://github.com/joongkyoonlee/hwpx-admin-doc 접속
2. 초록색 **Code** 버튼 → **Download ZIP**
3. 압축을 풀면 `hwpx-admin-doc-main` 폴더가 생긴다. **폴더 이름을 `hwpx-admin-doc`으로 바꾼다.**
4. 아래 위치로 폴더째 옮긴다.

| 에이전트 | 위치 |
|---|---|
| Claude Code (전역) | `~/.claude/skills/hwpx-admin-doc` |
| Claude Code (프로젝트) | `<프로젝트>/.claude/skills/hwpx-admin-doc` |
| Windows | `C:\Users\<사용자명>\.claude\skills\hwpx-admin-doc` |

GitHub에서 저장소 ZIP을 받는 자세한 방법은
[GitHub 공식 안내](https://docs.github.com/ko/repositories/working-with-files/using-files/downloading-source-code-archives)를 참고한다.

### 설치 확인

폴더 안에 `SKILL.md`가 **바로 보여야** 한다. `hwpx-admin-doc/hwpx-admin-doc/SKILL.md`처럼
한 겹 더 들어가 있으면 에이전트가 인식하지 못한다.

```bash
ls ~/.claude/skills/hwpx-admin-doc/SKILL.md
```

Claude Code라면 새 세션에서 `/skills`로 목록에 뜨는지 확인한다.

---

## 사용법

### 에이전트에게 맡기는 방법

설치 후 평소처럼 말하면 된다. 아래 표현이 나오면 스킬이 자동으로 걸린다.

- "이 자료로 교육계획(안) 만들어서 한글 파일로 줘"
- "행안부 가이드라인에 맞게 보고서 작성해줘"
- "이 개조식 문서를 서술식으로 바꿔서 HWPX로 뽑아줘"
- "AI 친화적 문서로 정리해줘"

에이전트는 문서 유형에 맞는 구조를 잡고 → 5대 규칙에 맞춰 본문을 쓰고 →
`.md` 원고를 만들고 → 변환기를 돌려 `.hwpx`를 산출하고 → 체크리스트로 검수한 뒤 전달한다.

### 변환기만 직접 쓰는 방법

에이전트 없이 원고를 직접 써서 변환해도 된다.

```bash
python3 scripts/build_hwpx.py samples/sample.md 결과.hwpx
```

다른 서식 템플릿을 쓰려면 `--template`에 `.json`(이 저장소 형식) 또는 `.hwpx` 파일을 준다:

```bash
python3 scripts/build_hwpx.py 원고.md 결과.hwpx --template 내템플릿.hwpx
```

기본 템플릿 `assets/template.json`은 HWPX 내부 XML을 그대로 담은 텍스트 파일이다.
저장소에는 ZIP 형식의 `.hwpx` 바이너리를 두지 않고, 변환기가 실행할 때 이 텍스트를
HWPX로 묶는다. 그래서 템플릿과 예시문서의 서식 정보를 모두 텍스트로 열어 검토할 수 있다.
필요하면 다음 명령으로 템플릿을 한글 파일로 꺼내 직접 열어 볼 수 있다.

```bash
python3 scripts/hwpx_package.py pack assets/template.json 템플릿.hwpx
```

---

## 원고 마크업

변환기가 읽는 줄 단위 문법이다. 마크다운과 비슷하지만 행정문서 항목기호를 그대로 쓴다.

| 줄 시작 | 의미 | 출력 서식 |
|---|---|---|
| `[별첨] <별첨> …` | 별첨 표제 | HY헤드라인M 18pt |
| `# 제목` | 문서 제목 | HY헤드라인M 20pt, 가운데 |
| `@ 대면보고 / 2026. 3. 6.(금) / 홍길동` | 보고 메타데이터 | 맑은 고딕 12pt, 가운데 |
| `> 문장` | 요약 본문 | 함초롬바탕 12pt (앞에 `요약` 제목 자동 삽입) |
| `1.` `가.` `1)` `(1)` `①` | 번호 항목 대제목 | 함초롬바탕 15pt Bold |
| `□ 대항목` | 대항목 | 15pt Bold |
| `○ 중항목` | 중항목 | 15pt, 1칸 들여쓰기 |
| `- 세부항목` | 세부항목 | 15pt, 2칸 |
| `· 최하위` | 최하위 항목 | 15pt, 3칸 |
| `※ 유의사항` | 참고·유의 | 12pt, 5칸 |
| `< 표 제목 >` | 표·그림 캡션 | 15pt Bold, 가운데 |
| `\| 열1 \| 열2 \|` | 단순 표 (첫 행이 머리글) | 12pt, 실선 격자 |
| 그 외 일반 줄 | 서술식 본문 문단 | 함초롬바탕 15pt |

문장 안 `**강조**`는 굵은 글씨가 된다. 빈 줄과 `//`로 시작하는 줄은 무시된다.
`□ ○ - · ※`는 변환기가 **유니코드 문자로 직접 출력**하므로, 한글의 자동 문단번호 기능을
쓰지 말라는 가이드라인 요건을 자동으로 만족한다.

전체 예시는 [`samples/sample.md`](samples/sample.md)에 있다.

---

## 적용되는 규칙

### 문장 — 서술식

주어와 서술어를 갖춘 완결된 문장으로 쓰고 `~함`, `~임`, `~할 계획임`으로 끝맺는다.
개조식 명사 나열은 주어·서술어가 생략되어 AI가 추론할 때 환각을 유발하므로 쓰지 않는다.
한 문장에 하나의 핵심 주장만 담고, `이것`·`동 사항` 같은 지시어 대신 대상명을 반복한다.
모든 수치에는 단위·기준시점·출처를 붙인다.

### 구조 — 요약 우선

문서 맨 앞에 3~6문장(250~500자) 분량의 요약을 반드시 둔다. 문서 유형별 표준 구조는
[`references/document-structures.md`](references/document-structures.md)에 정리돼 있다.
가장 많이 쓰는 보고서 구조는 다음과 같다.

```
별첨 표제(선택) → 문서 제목 → 보고 메타데이터 → 요약 →
1. 추진 배경 → 2. 주요 내용 → 3. 향후 계획 → <참고>·붙임
```

### 항목표시 — 유니코드 실문자

`Ⅰ. → 1. → 가. → 1) → (1) → ①` 번호 위계와 `□ → ○ → - → ·` 기호 위계를 상위 단계부터
건너뛰지 않고 쓴다. 기호 뒤에는 한 칸을 둔다. 한 항목이 4줄 이상이면 하위 항목으로 나눈다.
위계표와 코드포인트는 [`references/item-numbering.md`](references/item-numbering.md)에 있다.

### 서식 — 템플릿에 사전 반영

| 항목 | 값 |
|---|---|
| 용지 | A4 세로 210×297mm |
| 여백 | 좌·우 20mm, 위·아래 15mm, 머리말·꼬리말 각 10mm |
| 본문 글꼴 | 함초롬바탕 15pt (요약·표·주석은 12pt) |
| 제목 | HY헤드라인M 20pt, 가운데 정렬 |
| 줄 간격 | 150% |
| 문단 위 간격 | 10pt |
| 장평 / 자간 | 100% / 0% |
| 표 | 실선 0.12mm, 머리글 배경 `#DFE6F7`, 병합 없음 |

문서가 깨질 수 있는 '휴먼명조' 계열은 쓰지 않는다. 제목에 표·박스·장식선을 두르지 않는다.
분량을 맞추려고 장평·자간을 압축하는 편집은 금지된다.

### 표 — 단순 구조만

셀 병합, 표 안의 표, 대각선 셀, 장식용 빈 셀을 모두 금지한다. AI가 표 안 정보의 관계를
입체적으로 이해하지 못하기 때문이다. 조직도·체계도·상하위 관계도처럼 **관계를 담은 정보는
표 대신 서술식 문장으로 푼다.** 표를 넣었다면 **표 바로 다음 문단에 표의 핵심을 서술식
한 문장으로 다시 설명한다.** 그림·차트도 같다.

전체 규칙은 [`references/guideline.md`](references/guideline.md),
개조식→서술식 변환 예시는 [`references/writing-examples.md`](references/writing-examples.md)를 본다.

---

## 산출물 검증

생성된 HWPX는 ZIP 아카이브다. 열리는지 확인하려면:

```bash
python3 - <<'EOF'
import zipfile, xml.dom.minidom as md
z = zipfile.ZipFile('결과.hwpx')
[md.parseString(z.read(n)) for n in z.namelist() if n.rsplit('.',1)[-1] in ('xml','hpf','rdf')]
assert z.infolist()[0].filename == 'mimetype'
print('OK')
EOF
```

내용 검수는 [`references/checklist.md`](references/checklist.md)의 항목을 훑는다.
요약 유무, 종결어미 통일, 항목기호 위계, 표 병합, 수치 출처까지 30여 개 항목이 들어 있다.

---

## 구성

```
hwpx-admin-doc/
├─ SKILL.md                     스킬 정의 — 에이전트가 읽는 작업 절차
├─ references/
│  ├─ guideline.md              5대 규칙 상세
│  ├─ item-numbering.md         항목기호 위계·유니코드 코드포인트
│  ├─ writing-examples.md       개조식→서술식·표→서술식 변환 예시
│  ├─ document-structures.md    문서 유형별 표준 구조
│  ├─ design-system.md          디자인 토큰·타이포·간격 체계
│  ├─ template-styles.md        템플릿 내부 스타일 ID 지도
│  └─ checklist.md              제출 전 검수 체크리스트
├─ scripts/
│  ├─ build_hwpx.py             원고(.md) → HWPX 변환기
│  ├─ hwpx_package.py           HWPX ↔ 텍스트(JSON) 보관 형식 변환
│  └─ make_template.py          표준 예시문서 → template.json 재생성
├─ assets/
│  ├─ template.json             함초롬바탕 표준 서식 템플릿 (HWPX 내부 XML)
│  ├─ reference-example-1.json  행안부 가이드라인 적용 예시 (보고서형)
│  ├─ reference-example-3.json  행안부 교육 계획(안) 예시 (표 포함)
│  ├─ icon.png, logo.png        플러그인 아이콘
└─ samples/
   └─ sample.md                 입력 원고 예시
```

`assets/reference-example-*.json`은 행정안전부가 배포한 실제 표준 예시문서의 내부 XML을
텍스트로 옮긴 것이다. 서식 판단이 필요하면 이 파일에서 `Contents/header.xml`·`section0.xml`
항목을 바로 읽어 확인할 수 있다. 한글에서 열어 보려면
`python3 scripts/hwpx_package.py pack assets/reference-example-1.json 예시1.hwpx`로 되살린다.

이 스킬은 외부 네트워크에 접속하지 않으며, 원고(.md)를 읽고 결과 `.hwpx`를 쓰는 것 외에
다른 파일을 바꾸지 않는다.

---

## 요구 사항

- **Python 3** — 표준 라이브러리만 사용한다. `pip install`이 필요 없어 인터넷이 차단된
  내부망 PC, 클라우드 샌드박스, 개인 노트북 어디서든 그대로 동작한다.
- 산출된 `.hwpx`는 **한글(HWP) 2014 이상**에서 열린다. 한컴오피스 뷰어에서도 열람할 수 있다.
- 운영체제 제약은 없다. Windows·macOS·Linux 모두 동작한다.

---

## 관련 스킬

| 상황 | 스킬 |
|---|---|
| 클라우드·로컬에서 내용을 직접 작성해 문서를 만들 때 | **hwpx-admin-doc** (이 스킬) |
| 외부 전송이 차단된 내부망 PC에서 로컬 웹앱으로 작업할 때 | `admin-doc-local-writer` |
| 기존 HWPX 템플릿의 자리표시자를 치환하고 CSV를 표에 넣을 때 | `hwpx-report-automation` |

---

## 라이선스

MIT — [LICENSE](LICENSE) 참고.

행정안전부 「AI 시대 행정문서 작성 가이드라인」과 표준 예시문서는 대한민국 정부가 공개한
자료다. 이 저장소는 그 규칙을 기계가 실행할 수 있는 형태로 옮긴 것이다.
