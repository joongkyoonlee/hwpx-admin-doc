#!/usr/bin/env python3
"""
make_template.py — 행정안전부 표준 예시문서(예시1)에서 template.hwpx 를 재생성한다.

사용법:
    python3 make_template.py <예시1.hwpx> <template.hwpx>

원본 예시문서의 용지·글꼴·문단 스타일을 그대로 보존하면서 다음을 추가한다.
    borderFill 6  : 표 일반 셀 (실선 0.12mm)
    borderFill 7  : 표 머리글 셀 (실선 0.12mm + 배경 #DFE6F7)
    charPr    21  : 맑은 고딕 12pt Bold  (표 머리글 글자)
    charPr    22  : 함초롬바탕 12pt Bold (12pt 본문 강조)
    paraPr    45  : 가운데 정렬, 들여쓰기 0, 줄간격 130% (표 셀·캡션)
본문(section0.xml)은 secPr만 남기고 비운다.
"""
import os, re, sys, shutil, zipfile, tempfile

BORDERFILLS = (
    '<hh:borderFill id="6" threeD="0" shadow="0" centerLine="NONE" breakCellSeparateLine="0">'
    '<hh:slash type="NONE" Crooked="0" isCounter="0"/><hh:backSlash type="NONE" Crooked="0" isCounter="0"/>'
    '<hh:leftBorder type="SOLID" width="0.12 mm" color="#000000"/>'
    '<hh:rightBorder type="SOLID" width="0.12 mm" color="#000000"/>'
    '<hh:topBorder type="SOLID" width="0.12 mm" color="#000000"/>'
    '<hh:bottomBorder type="SOLID" width="0.12 mm" color="#000000"/>'
    '<hh:diagonal type="SOLID" width="0.1 mm" color="#000000"/></hh:borderFill>'
    '<hh:borderFill id="7" threeD="0" shadow="0" centerLine="NONE" breakCellSeparateLine="0">'
    '<hh:slash type="NONE" Crooked="0" isCounter="0"/><hh:backSlash type="NONE" Crooked="0" isCounter="0"/>'
    '<hh:leftBorder type="SOLID" width="0.12 mm" color="#000000"/>'
    '<hh:rightBorder type="SOLID" width="0.12 mm" color="#000000"/>'
    '<hh:topBorder type="SOLID" width="0.12 mm" color="#000000"/>'
    '<hh:bottomBorder type="SOLID" width="0.12 mm" color="#000000"/>'
    '<hh:diagonal type="SOLID" width="0.1 mm" color="#000000"/>'
    '<hc:fillBrush><hc:winBrush faceColor="#DFE6F7" hatchColor="#999999" alpha="0"/></hc:fillBrush>'
    '</hh:borderFill>'
)


def bumped(xml, tag, plus):
    m = re.search(r'<hh:%s itemCnt="(\d+)">' % tag, xml)
    n = int(m.group(1)) + plus
    return xml[:m.start()] + '<hh:%s itemCnt="%d">' % (tag, n) + xml[m.end():]


def clone(xml, tag, src_id, new_id):
    m = re.search(r'<hh:%s id="%d"[ >].*?</hh:%s>' % (tag, src_id, tag), xml, re.S)
    return m.group(0).replace('<hh:%s id="%d"' % (tag, src_id),
                              '<hh:%s id="%d"' % (tag, new_id), 1)


def make_bold(block):
    if '<hh:bold/>' in block:
        return block
    return block.replace('<hh:underline', '<hh:bold/><hh:underline', 1)


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    src, out = sys.argv[1], sys.argv[2]
    tmp = tempfile.mkdtemp()
    with zipfile.ZipFile(src) as z:
        z.extractall(tmp)

    hp = os.path.join(tmp, 'Contents', 'header.xml')
    x = open(hp, encoding='utf-8').read()

    x = x.replace('</hh:borderFills>', BORDERFILLS + '</hh:borderFills>', 1)
    x = bumped(x, 'borderFills', 2)

    cp21 = make_bold(clone(x, 'charPr', 10, 21))   # 맑은 고딕 12pt → Bold
    cp22 = make_bold(clone(x, 'charPr', 18, 22))   # 함초롬바탕 12pt → Bold
    x = x.replace('</hh:charProperties>', cp21 + cp22 + '</hh:charProperties>', 1)
    x = bumped(x, 'charProperties', 2)

    pp45 = clone(x, 'paraPr', 11, 45).replace('horizontal="LEFT"', 'horizontal="CENTER"')
    x = x.replace('</hh:paraProperties>', pp45 + '</hh:paraProperties>', 1)
    x = bumped(x, 'paraProperties', 1)
    open(hp, 'w', encoding='utf-8').write(x)

    sp = os.path.join(tmp, 'Contents', 'section0.xml')
    s = open(sp, encoding='utf-8').read()
    secpr = re.search(r'<hp:secPr\b.*?</hp:secPr>', s, re.S).group(0)
    head = s[:s.index('<hp:p ')]
    body = ('<hp:p id="0" paraPrIDRef="21" styleIDRef="0" pageBreak="0" '
            'columnBreak="0" merged="0"><hp:run charPrIDRef="12">'
            + secpr + '</hp:run></hp:p>')
    open(sp, 'w', encoding='utf-8').write(head + body + '</hs:sec>')

    prv = os.path.join(tmp, 'Preview', 'PrvText.txt')
    if os.path.exists(prv):
        open(prv, 'w', encoding='utf-8').write('')

    if os.path.exists(out):
        os.remove(out)
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        z.write(os.path.join(tmp, 'mimetype'), 'mimetype', compress_type=zipfile.ZIP_STORED)
        for root, _, files in os.walk(tmp):
            for f in files:
                full = os.path.join(root, f)
                rel = os.path.relpath(full, tmp).replace(os.sep, '/')
                if rel == 'mimetype':
                    continue
                z.write(full, rel)
    shutil.rmtree(tmp)
    print('템플릿 생성 완료:', out)


if __name__ == '__main__':
    main()
