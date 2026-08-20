#!/usr/bin/env python3
"""
build_hwpx.py — 「AI 시대 행정문서 작성 가이드라인」 서식의 HWPX(한글) 문서 생성기

사용법:
    python3 build_hwpx.py <입력.md> <출력.hwpx> [--template <template.hwpx>] [--no-auto-summary-heading]

입력 원고(.md)의 줄 단위 마크업
────────────────────────────────────────────────────────────────────────
    [별첨] <별첨> 문서 작성 예시     별첨 표제 (HY헤드라인M 18pt)
    # 제목                          문서 제목 (HY헤드라인M 20pt, 가운데)
    @ 대면보고 / 2026. 3. 6.(금) / 홍길동
                                    보고 메타데이터 (맑은 고딕 12pt, 가운데)
    > 요약 문장                     요약 본문 (함초롬바탕 12pt)
                                    ※ 첫 요약 줄 앞에 '요약' 제목을 자동 삽입
    1. / 가. / 1) / (1) / ①         번호 항목 대제목 (함초롬바탕 15pt Bold)
    □ 대항목                        대항목 (15pt Bold)
    ○ 중항목   (또는 `* `)          중항목 (15pt, 1칸 들여쓰기)
    - 세부항목                      세부항목 (15pt, 2칸)
    · 최하위   (또는 `. `)          최하위 항목 (15pt, 3칸)
    ※ 유의사항                      참고·유의 (12pt, 5칸)
    < 표 제목 >                     표·그림 캡션 (가운데, 15pt Bold)
    | 열1 | 열2 | 열3 |             단순 표. 첫 행이 머리글이 된다.
    (그 외 일반 줄)                 서술식 본문 문단 (주어·서술어를 갖춘 문장)

    문장 안의 **강조** 는 굵은 글씨로 출력된다.
    빈 줄은 무시된다. `//` 로 시작하는 줄은 주석으로 무시된다.

규칙
────────────────────────────────────────────────────────────────────────
  · 특수기호 □ ○ - · ※ 는 실제 유니코드 문자로 출력된다.
  · 글꼴·용지·줄간격은 행정안전부 표준 예시문서에서 추출한 템플릿을 따른다.
  · 표는 셀 병합·중첩·대각선 없이 단순 격자표로만 생성된다.
"""
import sys, os, re, html, zipfile, shutil, tempfile

# ── 템플릿(행정안전부 표준 예시문서 기반)에서 검증된 스타일 ID ───────────────
#    (paraPrIDRef, charPrIDRef)
STYLE = {
    "annex":   ("20", "9"),    # 별첨 표제      HY헤드라인M 18pt
    "title":   ("21", "12"),   # 문서 제목      HY헤드라인M 20pt 가운데
    "meta":    ("22", "14"),   # 보고 메타데이터 맑은 고딕 12pt 가운데
    "sumhead": ("24", "17"),   # '요약' 제목    함초롬바탕 15pt Bold
    "summary": ("23", "18"),   # 요약 본문      함초롬바탕 12pt
    "hnum":    ("24", "17"),   # 1. 가. 1) 번호 대제목 15pt Bold
    "box":     ("24", "17"),   # □ 대항목       15pt Bold
    "bullet":  ("25", "16"),   # ○ 중항목       15pt
    "dash":    ("27", "16"),   # - 세부항목     15pt
    "dot":     ("27", "16"),   # · 최하위항목   15pt
    "note":    ("27", "18"),   # ※ 참고·유의   12pt
    "caption": ("45", "17"),   # 표·그림 캡션   15pt Bold 가운데
    "body":    ("23", "16"),   # 서술식 본문    15pt
    "cellh":   ("45", "21"),   # 표 머리글 셀   맑은 고딕 12pt Bold 가운데
    "cellc":   ("45", "18"),   # 표 본문 셀(가운데) 함초롬바탕 12pt
    "cell":    ("11", "18"),   # 표 본문 셀(왼쪽)  함초롬바탕 12pt
}
# 굵게(**...**) 대응 글자모양
BOLD_OF = {"16": "17", "18": "22", "17": "17", "21": "21", "12": "12",
           "14": "14", "9": "9"}
# 항목기호와 들여쓰기(예시문서의 선행 공백 관행을 그대로 따름)
MARK = {"box": "□ ", "bullet": " ○ ", "dash": "  - ", "dot": "   · ", "note": "     ※ "}

# 표 서식
BF_CELL, BF_HEAD = "6", "7"           # borderFill ID
TEXT_WIDTH = 48190                    # A4 210mm − 좌우 20mm (HWPUNIT)
ROW_HEIGHT = 3400

_pid = [1000]


def nid():
    _pid[0] += 1
    return _pid[0]


def esc(t):
    return html.escape(t, quote=False)


def runs(text, char):
    """**강조** 를 굵은 run 으로 분리한다."""
    bold = BOLD_OF.get(char, char)
    out = []
    for i, part in enumerate(re.split(r"\*\*(.+?)\*\*", text)):
        if not part:
            continue
        out.append(f'<hp:run charPrIDRef="{bold if i % 2 else char}">'
                   f'<hp:t>{esc(part)}</hp:t></hp:run>')
    if not out:
        out.append(f'<hp:run charPrIDRef="{char}"><hp:t></hp:t></hp:run>')
    return "".join(out)


def para(kind, text, extra_run=""):
    p, c = STYLE[kind]
    return (f'<hp:p id="{nid()}" paraPrIDRef="{p}" styleIDRef="0" '
            f'pageBreak="0" columnBreak="0" merged="0">'
            f'{extra_run}{runs(MARK.get(kind, "") + text, c)}</hp:p>')


def cell_para(kind, text):
    p, c = STYLE[kind]
    return (f'<hp:p id="{nid()}" paraPrIDRef="{p}" styleIDRef="0" '
            f'pageBreak="0" columnBreak="0" merged="0">{runs(text, c)}</hp:p>')


def table(rows):
    """rows: [[셀문자열, ...], ...]  첫 행을 머리글로 처리한다."""
    ncol = max(len(r) for r in rows)
    rows = [r + [""] * (ncol - len(r)) for r in rows]
    w = TEXT_WIDTH // ncol
    widths = [w] * ncol
    widths[-1] = TEXT_WIDTH - w * (ncol - 1)
    height = ROW_HEIGHT * len(rows)

    trs = []
    for r, row in enumerate(rows):
        tcs = []
        for c, val in enumerate(row):
            head = (r == 0)
            kind = "cellh" if head else ("cellc" if len(val) <= 12 else "cell")
            tcs.append(
                f'<hp:tc name="" header="{1 if head else 0}" hasMargin="0" protect="0" '
                f'editable="0" dirty="0" borderFillIDRef="{BF_HEAD if head else BF_CELL}">'
                f'<hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" '
                f'vertAlign="CENTER" linkListIDRef="0" linkListNextIDRef="0" '
                f'textWidth="0" textHeight="0" hasTextRef="0" hasNumRef="0">'
                f'{cell_para(kind, val)}</hp:subList>'
                f'<hp:cellAddr colAddr="{c}" rowAddr="{r}"/>'
                f'<hp:cellSpan colSpan="1" rowSpan="1"/>'
                f'<hp:cellSz width="{widths[c]}" height="{ROW_HEIGHT}"/>'
                f'<hp:cellMargin left="510" right="510" top="141" bottom="141"/></hp:tc>')
        trs.append("<hp:tr>" + "".join(tcs) + "</hp:tr>")

    tbl = (f'<hp:tbl id="{nid()}" zOrder="0" numberingType="TABLE" '
           f'textWrap="TOP_AND_BOTTOM" textFlow="BOTH_SIDES" lock="0" '
           f'dropcapstyle="None" pageBreak="CELL" repeatHeader="1" '
           f'rowCnt="{len(rows)}" colCnt="{ncol}" cellSpacing="0" '
           f'borderFillIDRef="{BF_CELL}" noAdjust="0">'
           f'<hp:sz width="{TEXT_WIDTH}" widthRelTo="ABSOLUTE" height="{height}" '
           f'heightRelTo="ABSOLUTE" protect="0"/>'
           f'<hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" '
           f'allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" horzRelTo="PARA" '
           f'vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/>'
           f'<hp:outMargin left="0" right="0" top="0" bottom="0"/>'
           f'<hp:inMargin left="283" right="283" top="141" bottom="141"/>'
           + "".join(trs) + '</hp:tbl>')
    return (f'<hp:p id="{nid()}" paraPrIDRef="45" styleIDRef="0" pageBreak="0" '
            f'columnBreak="0" merged="0"><hp:run charPrIDRef="18">{tbl}'
            f'<hp:t/></hp:run></hp:p>')


NUM_RE = re.compile(r"^(?:[ⅠⅡⅢⅣⅤ]\.|\d+\.|[가-힣]\.|\d+\)|[가-힣]\)|\(\d+\)|\([가-힣]\)|[①-⑮]|[㉮-㉻])\s")


def classify(line):
    s = line.strip()
    if not s or s.startswith("//"):
        return None, ""
    if s.startswith("[별첨]"):
        return "annex", s[4:].strip()
    if s.startswith("# "):
        return "title", s[2:].strip()
    if s.startswith("@ "):
        return "meta", s[2:].strip()
    if s.startswith("> "):
        return "summary", s[2:].strip()
    if s.startswith("|") and s.endswith("|"):
        return "row", s
    if s.startswith("<") and s.endswith(">"):
        return "caption", s
    if s.startswith("※"):
        return "note", s[1:].strip()
    if NUM_RE.match(s):
        return "hnum", s
    if s.startswith("□") or s.startswith("[]"):
        return "box", re.sub(r"^(□|\[\])\s*", "", s)
    if s.startswith("○") or s.startswith("* "):
        return "bullet", re.sub(r"^(○|\*)\s*", "", s)
    if s.startswith("- "):
        return "dash", s[2:].strip()
    if s.startswith("·") or s.startswith(". "):
        return "dot", re.sub(r"^(·|\.)\s*", "", s)
    return "body", s


def split_row(s):
    cells = [c.strip() for c in s.strip().strip("|").split("|")]
    return cells


def is_separator(cells):
    return all(re.fullmatch(r":?-{2,}:?", c or "") for c in cells if c is not None) and bool(cells)


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    src, out = sys.argv[1], sys.argv[2]
    auto_sumhead = "--no-auto-summary-heading" not in sys.argv
    here = os.path.dirname(os.path.abspath(__file__))
    tpl = os.path.join(here, "..", "assets", "template.hwpx")
    if "--template" in sys.argv:
        tpl = sys.argv[sys.argv.index("--template") + 1]
    elif not os.path.exists(tpl):
        tpl = os.path.join(here, "template.hwpx")
    if not os.path.exists(tpl):
        sys.exit(f"템플릿을 찾을 수 없음: {tpl}")

    lines = open(src, encoding="utf-8").read().splitlines()

    tmp = tempfile.mkdtemp()
    with zipfile.ZipFile(tpl) as z:
        z.extractall(tmp)
    sec_path = os.path.join(tmp, "Contents", "section0.xml")
    xml = open(sec_path, encoding="utf-8").read()
    head = xml[:xml.index("<hp:p ")]
    secpr = re.search(r"<hp:secPr\b.*?</hp:secPr>", xml, re.S)
    secpr = secpr.group(0) if secpr else ""

    body, pending, first_para = [], [], True
    title_done = summary_started = False

    def flush_table():
        if pending:
            body.append(table(pending))
            pending.clear()

    for ln in lines:
        kind, text = classify(ln)
        if kind is None:
            continue
        if kind == "row":
            cells = split_row(text)
            if is_separator(cells):
                continue
            pending.append(cells)
            continue
        flush_table()

        extra = ""
        if first_para:                       # 첫 문단에 구역 설정을 실어 보낸다
            extra = f'<hp:run charPrIDRef="{STYLE[kind][1]}">{secpr}</hp:run>'
            first_para = False

        if kind == "title":
            if title_done:
                kind = "hnum"
            else:
                title_done = True
        if kind == "summary" and auto_sumhead and not summary_started:
            summary_started = True
            body.append(para("sumhead", "요약", extra))
            extra = ""
        body.append(para(kind, text, extra))

    flush_table()

    if first_para:                            # 내용이 전혀 없을 때
        body.append(para("title", "", f'<hp:run charPrIDRef="12">{secpr}</hp:run>'))

    open(sec_path, "w", encoding="utf-8").write(head + "".join(body) + "</hs:sec>")

    prv = os.path.join(tmp, "Preview", "PrvText.txt")
    if os.path.exists(prv):
        plain = [t for k, t in (classify(l) for l in lines) if k and k != "row"]
        open(prv, "w", encoding="utf-8").write("\n".join(plain)[:2000])

    if os.path.exists(out):
        os.remove(out)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(os.path.join(tmp, "mimetype"), "mimetype",
                compress_type=zipfile.ZIP_STORED)
        for root, _, files in os.walk(tmp):
            for f in files:
                full = os.path.join(root, f)
                rel = os.path.relpath(full, tmp).replace(os.sep, "/")
                if rel == "mimetype":
                    continue
                z.write(full, rel)
    shutil.rmtree(tmp)
    print(f"생성 완료: {out} (문단·표 {len(body)}개)")


if __name__ == "__main__":
    main()
