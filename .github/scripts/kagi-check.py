"""Supabase の鍵（JWT の形）を全部さがし、公開用の anon の鍵だけかを確かめる。

ページに入れてよいのは anon の鍵だけ（CLAUDE.md の約束 3）。
service_role など、ほかの役割の鍵が見つかったら、場所を書いて失敗にする。
鍵の中身そのものは画面に出さない。
"""
import base64
import json
import pathlib
import re
import sys

JWT = re.compile(rb"eyJ[A-Za-z0-9_-]{10,}\.(eyJ[A-Za-z0-9_-]{10,})\.[A-Za-z0-9_-]{10,}")
SKIP_DIRS = {".git", "node_modules"}

bad = []
ok = 0
for path in sorted(pathlib.Path(".").rglob("*")):
    if not path.is_file() or SKIP_DIRS & set(path.parts):
        continue
    try:
        data = path.read_bytes()
    except OSError:
        continue
    for m in JWT.finditer(data):
        line = data.count(b"\n", 0, m.start()) + 1
        payload = m.group(1) + b"=" * (-len(m.group(1)) % 4)
        try:
            claims = json.loads(base64.urlsafe_b64decode(payload))
        except Exception:
            continue  # JWT の形に見えるが中身が読めないもの（ほかの文字列）は見ない
        role = claims.get("role")
        if role == "anon":
            ok += 1
        elif role is not None or "supabase" in str(claims.get("iss", "")):
            bad.append(f"{path}:{line} 役割={role}")

print(f"公開用の anon の鍵：{ok} か所")
if bad:
    print("anon ではない鍵が見つかりました。すぐに消して、Supabase で鍵を作り直してください：")
    for b in bad:
        print("  " + b)
    sys.exit(1)
print("anon ではない鍵はありません。")
