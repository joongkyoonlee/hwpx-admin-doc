"""
hwpx_package.py — HWPX 패키지를 사람이 읽을 수 있는 JSON 텍스트로 보관하고 되살리는 도구

HWPX는 XML 파일 몇 개를 묶은 ZIP 아카이브다. 이 저장소는 템플릿과 표준 예시문서를
ZIP(.hwpx) 대신 내부 XML을 그대로 담은 JSON(`assets/*.json`)으로 보관한다.
그래서 저장소의 모든 서식 정보를 텍스트로 열어 확인할 수 있다.

JSON 형식:
    {
      "format": "hwpx-unpacked/1",
      "source": "설명",
      "entries": [
        {"path": "mimetype", "compress": "stored", "text": "application/hwp+zip"},
        {"path": "Contents/header.xml", "compress": "deflated", "text": "<?xml ...>"},
        {"path": "Preview/PrvImage.png", "compress": "stored", "blank_png": true}
      ]
    }

`blank_png` 항목은 미리보기 그림 자리다. 한글은 문서를 저장할 때 미리보기를 새로
그리므로, 변환 시 흰색 PNG를 파이썬 표준 라이브러리로 만들어 채운다.

명령줄 사용법:
    python3 hwpx_package.py pack   <폴더|.json> <출력.hwpx>    JSON → HWPX
    python3 hwpx_package.py unpack <입력.hwpx>  <출력.json>    HWPX → JSON
"""
import json
import os
import struct
import sys
import zipfile
import zlib

FORMAT = "hwpx-unpacked/1"
MIMETYPE = "application/hwp+zip"


def blank_png(width=1, height=1):
    """흰색 PNG 바이트를 만든다(표준 라이브러리만 사용)."""
    def chunk(tag, data):
        body = tag + data
        return (struct.pack(">I", len(data)) + body
                + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF))
    row = b"\x00" + b"\xff\xff\xff" * width
    raw = row * height
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9))
            + chunk(b"IEND", b""))


def load_entries(path):
    """템플릿(.json 또는 .hwpx)을 [(경로, 바이트, stored여부), ...] 로 읽는다."""
    if path.lower().endswith(".json"):
        with open(path, encoding="utf-8") as f:
            doc = json.load(f)
        if doc.get("format") != FORMAT:
            raise ValueError(f"지원하지 않는 템플릿 형식: {doc.get('format')}")
        out = []
        for e in doc["entries"]:
            if e.get("blank_png"):
                data = blank_png()
            else:
                data = e["text"].encode("utf-8")
            out.append((e["path"], data, e.get("compress") == "stored"))
        return out
    with zipfile.ZipFile(path) as z:
        return [(i.filename, z.read(i.filename), i.compress_type == zipfile.ZIP_STORED)
                for i in z.infolist()]


def extract(path, folder):
    """템플릿을 폴더에 풀어 놓는다(.json 과 .hwpx 모두 지원)."""
    for name, data, _ in load_entries(path):
        full = os.path.join(folder, *name.split("/"))
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "wb") as f:
            f.write(data)


def write_hwpx_from_folder(folder, out):
    """폴더를 HWPX(ZIP)로 묶는다. mimetype 은 첫 항목·무압축으로 넣는다."""
    if os.path.exists(out):
        os.remove(out)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        mt = os.path.join(folder, "mimetype")
        if os.path.exists(mt):
            z.write(mt, "mimetype", compress_type=zipfile.ZIP_STORED)
        else:
            z.writestr(zipfile.ZipInfo("mimetype"), MIMETYPE,
                       compress_type=zipfile.ZIP_STORED)
        for root, dirs, files in os.walk(folder):
            dirs.sort()
            for fn in sorted(files):
                full = os.path.join(root, fn)
                rel = os.path.relpath(full, folder).replace(os.sep, "/")
                if rel == "mimetype":
                    continue
                z.write(full, rel)


def write_json(entries, out, source=""):
    """[(경로, 바이트, stored여부), ...] 를 JSON 텍스트로 저장한다."""
    items = []
    for name, data, stored in entries:
        item = {"path": name, "compress": "stored" if stored else "deflated"}
        if name.lower().endswith(".png"):
            item["blank_png"] = True
        else:
            item["text"] = data.decode("utf-8")
        items.append(item)
    doc = {"format": FORMAT, "source": source, "entries": items}
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
        f.write("\n")


def folder_entries(folder):
    """폴더 내용을 mimetype 을 맨 앞에 둔 항목 목록으로 읽는다."""
    out = []
    mt = os.path.join(folder, "mimetype")
    if os.path.exists(mt):
        with open(mt, "rb") as f:
            out.append(("mimetype", f.read(), True))
    for root, dirs, files in os.walk(folder):
        dirs.sort()
        for fn in sorted(files):
            full = os.path.join(root, fn)
            rel = os.path.relpath(full, folder).replace(os.sep, "/")
            if rel == "mimetype":
                continue
            with open(full, "rb") as f:
                out.append((rel, f.read(), False))
    return out


def main():
    if len(sys.argv) != 4 or sys.argv[1] not in ("pack", "unpack"):
        print(__doc__)
        sys.exit(1)
    cmd, src, out = sys.argv[1:]
    if cmd == "unpack":
        write_json(load_entries(src), out, source=os.path.basename(src))
        print("JSON 저장 완료:", out)
    else:
        import tempfile, shutil
        tmp = tempfile.mkdtemp()
        try:
            if os.path.isdir(src):
                shutil.copytree(src, tmp, dirs_exist_ok=True)
            else:
                extract(src, tmp)
            write_hwpx_from_folder(tmp, out)
        finally:
            shutil.rmtree(tmp)
        print("HWPX 저장 완료:", out)


if __name__ == "__main__":
    main()
