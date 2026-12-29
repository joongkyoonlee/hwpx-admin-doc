# 템플릿(template.json) 내부 스타일 ID 지도

`assets/template.json`은 HWPX 내부 XML을 텍스트로 담은 템플릿으로, 행정안전부 표준 예시문서(예시1, 정보공개제도과)에서 본문만 비우고
표 서식을 보강해 만든 템플릿이다. `scripts/build_hwpx.py`의 `STYLE` 표는 아래 ID를 참조한다.

템플릿을 다시 만들려면:

```bash
python3 scripts/make_template.py assets/reference-example-1.json assets/template.json
```

---

## 문단 모양 (paraPr)

| ID | 정렬 | 내어쓰기 | 문단 위 | 줄간격 | 쓰임 |
|---:|---|---:|---:|---:|---|
| 11 | LEFT | 0 | 0 | 130% | 표 본문 셀(왼쪽 정렬) |
| 20 | JUSTIFY | -6096 | 0 | 150% | 별첨 표제 |
| 21 | CENTER | 0 | 10pt | 150% | 문서 제목 |
| 22 | CENTER | -13228 | 10pt | 110% | 보고 메타데이터 |
| 23 | JUSTIFY | 0 | 10pt | 150% | 요약 본문 · 서술식 본문 |
| 24 | JUSTIFY | -4496 | 10pt | 150% | `요약` 제목 · 번호 대제목 · `□` |
| 25 | JUSTIFY | -6106 | 10pt | 150% | `○` 중항목 |
| 27 | JUSTIFY | -6220 | 10pt | 150% | `-` 세부항목 · `·` · `※` |
| **45** | CENTER | 0 | 0 | 130% | 표 머리글 셀 · 캡션 *(추가됨)* |

원본 예시문서에는 paraPr 26·28~44도 있으나, 수작업 편집으로 생긴 내어쓰기 수치만 조금씩
다른 사실상 동일한 스타일이다. 새 문서에서는 위 표의 ID만 쓴다.

## 글자 모양 (charPr)

| ID | 글꼴 | 크기 | 굵기 | 쓰임 |
|---:|---|---:|---|---|
| 9 | HY헤드라인M | 18pt | | 별첨 표제 |
| 12 | HY헤드라인M | 20pt | | 문서 제목 |
| 14 | 맑은 고딕 | 12pt | | 보고 메타데이터 |
| 16 | 함초롬바탕 | 15pt | | 항목 본문 · 서술식 본문 |
| 17 | 함초롬바탕 | 15pt | **Bold** | 대제목 · `□` · 캡션 · 15pt 강조 |
| 18 | 함초롬바탕 | 12pt | | 요약 본문 · `※` · 표 본문 셀 |
| **21** | 맑은 고딕 | 12pt | **Bold** | 표 머리글 셀 *(추가됨)* |
| **22** | 함초롬바탕 | 12pt | **Bold** | 12pt 본문 강조 *(추가됨)* |

## 테두리·배경 (borderFill)

| ID | 내용 |
|---:|---|
| 1~5 | 원본 예시문서의 기본 테두리(대부분 NONE) |
| **6** | 표 일반 셀 — 실선 0.12mm `#000000` *(추가됨)* |
| **7** | 표 머리글 셀 — 실선 0.12mm + 배경 `#DFE6F7` *(추가됨)* |

## 용지 (secPr / pagePr)

```
width=59528  height=84186          A4 세로 210×297mm
left=5669    right=5669            좌·우 20mm
top=4251     bottom=4252           위·아래 15mm
header=2834  footer=2834           머리말·꼬리말 10mm
본문 폭 = 59528 − 5669 − 5669 = 48190 HWPUNIT (170mm)
```

`build_hwpx.py`는 원본 템플릿의 `<hp:secPr>` 블록을 그대로 첫 문단에 실어 보내므로
용지 설정이 보존된다.

---

## 스타일을 추가하고 싶을 때

1. `assets/reference-example-*.json`의 `Contents/header.xml` 항목에서 원하는 스타일 정의를 찾는다.
2. `scripts/make_template.py`의 방식대로 새 ID로 복제해 넣고 `itemCnt`를 함께 올린다. **`itemCnt`를 올리지 않으면 한글이 파일을 열지 못한다.**
3. `build_hwpx.py`의 `STYLE` 표에 새 항목을 등록한다.
4. 생성물의 XML이 well-formed인지, 본문이 참조하는 모든 ID가 header에 존재하는지 확인한다.

```bash
python3 - <<'EOF'
import zipfile, re, xml.dom.minidom as md
z = zipfile.ZipFile('결과.hwpx')
[md.parseString(z.read(n)) for n in z.namelist() if n.rsplit('.',1)[-1] in ('xml','hpf','rdf')]
h = z.read('Contents/header.xml').decode(); s = z.read('Contents/section0.xml').decode()
for tag, ref in [('paraPr','paraPrIDRef'), ('charPr','charPrIDRef'), ('borderFill','borderFillIDRef')]:
    have = set(re.findall(r'<hh:%s id="(\d+)"' % tag, h))
    used = set(re.findall(r'%s="(\d+)"' % ref, s))
    print(tag, '누락:', sorted(used - have) or '없음')
EOF
```
