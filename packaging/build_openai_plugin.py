#!/usr/bin/env python3
"""OpenAI(ChatGPT·Codex) 플러그인 디렉터리 제출용 ZIP 빌더.

저장소(플러그인 루트)에서 아래 구조의 Agent Plugins ZIP을 만든다.

    plugin.json                          ← packaging/openai/plugin.json
    README.md
    LICENSE
    assets/icon.png, assets/logo.png     ← 플러그인 아이콘(composerIcon, logo)
    skills/hwpx-admin-doc/SKILL.md       ← 저장소 루트의 SKILL.md
    skills/hwpx-admin-doc/references/
    skills/hwpx-admin-doc/scripts/
    skills/hwpx-admin-doc/samples/
    skills/hwpx-admin-doc/assets/*.hwpx  ← 스킬 자산(template.hwpx 등)

skills.sh 설치(저장소 루트의 SKILL.md)와 Claude 플러그인(.claude-plugin/plugin.json)은
저장소 배치를 그대로 쓰므로 이 스크립트는 저장소 파일을 변경하지 않는다.

사용법:
    python3 packaging/build_openai_plugin.py <출력.zip>
"""
import os
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_NAME = "hwpx-admin-doc"
# 저장소 루트 → ZIP 안 skills/hwpx-admin-doc/ 아래로 옮기는 항목
SKILL_DIRS = ["references", "scripts", "samples"]
# 플러그인 아이콘: ZIP 루트 assets/ 아래에만 둔다
ICONS = ["assets/icon.png", "assets/logo.png"]
SKIP_DIRS = {"__pycache__"}
SKIP_EXT = {".pyc", ".pyo"}
FIXED_TIME = (2026, 1, 1, 0, 0, 0)


def add(z, src, arcname):
    info = zipfile.ZipInfo(arcname, date_time=FIXED_TIME)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = (0o644 & 0xFFFF) << 16
    with open(src, "rb") as f:
        z.writestr(info, f.read())


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    out = sys.argv[1]
    if os.path.exists(out):
        os.remove(out)

    manifest = os.path.join(ROOT, "packaging", "openai", "plugin.json")
    entries = [(manifest, "plugin.json"),
               (os.path.join(ROOT, "README.md"), "README.md"),
               (os.path.join(ROOT, "LICENSE"), "LICENSE")]
    for rel in ICONS:
        entries.append((os.path.join(ROOT, rel), rel))

    skill_root = os.path.join(ROOT, "SKILL.md")
    entries.append((skill_root, f"skills/{SKILL_NAME}/SKILL.md"))
    for d in SKILL_DIRS:
        base = os.path.join(ROOT, d)
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = sorted(x for x in dirnames if x not in SKIP_DIRS)
            for fn in sorted(filenames):
                if os.path.splitext(fn)[1] in SKIP_EXT:
                    continue
                full = os.path.join(dirpath, fn)
                rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
                entries.append((full, f"skills/{SKILL_NAME}/{rel}"))
    # 스킬 자산(.hwpx)만 스킬 폴더로; 아이콘 PNG는 플러그인 루트에만 둔다
    assets_dir = os.path.join(ROOT, "assets")
    for fn in sorted(os.listdir(assets_dir)):
        if fn.endswith(".hwpx"):
            entries.append((os.path.join(assets_dir, fn),
                            f"skills/{SKILL_NAME}/assets/{fn}"))

    for src, _ in entries:
        if not os.path.isfile(src):
            sys.exit(f"파일이 없습니다: {src}")

    entries.sort(key=lambda e: e[1])
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for src, arc in entries:
            add(z, src, arc)
    size = os.path.getsize(out)
    print(f"생성 완료: {out} ({len(entries)}개 파일, {size:,} bytes)")


if __name__ == "__main__":
    main()
