# hwpx-admin-doc

행정안전부 「AI 시대 행정문서 작성 가이드라인」과 부처 표준 예시문서 서식에 맞춰
한국어 행정문서를 작성하고 **한글(HWPX)** 파일로 산출하는 Agent Skill이다.

## 빠른 사용

```bash
python3 scripts/build_hwpx.py samples/sample.md 결과.hwpx
```

## 구성

```
SKILL.md                      스킬 정의 및 사용법
references/
  guideline.md                5대 규칙 상세
  item-numbering.md           항목기호 위계·유니코드 표
  writing-examples.md         개조식→서술식 변환 예시
  document-structures.md      문서 유형별 표준 구조
  design-system.md            디자인 토큰·타이포·간격 체계
  template-styles.md          템플릿 내부 스타일 ID 지도
  checklist.md                제출 전 검수 체크리스트
scripts/
  build_hwpx.py               원고(.md) → HWPX 변환기
  make_template.py            표준 예시문서 → template.hwpx 재생성
assets/
  template.hwpx               함초롬바탕 표준 서식 템플릿
  reference-example-1.hwpx    행안부 표준 예시문서 (보고서형)
  reference-example-3.hwpx    행안부 표준 예시문서 (교육 계획, 표 포함)
samples/
  sample.md                   입력 원고 예시
```

## 요구 사항

- Python 3 — **표준 라이브러리만** 사용한다. 별도 설치가 없어 클라우드 샌드박스와 로컬 PC 모두에서 그대로 동작한다.
- 결과 `.hwpx`는 한글(HWP) 2014 이상에서 열린다.

## 라이선스

MIT
