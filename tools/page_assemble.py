# 教材のページ（HTML）を、下書き（テンプレート）に確かめたファイルと控えの表示を差し込んで組み立てる。
# コードや表示を手で写すと字面がずれるので、確かめたものから HTML の形（&lt; など）にして差し込む
# （08・09 でページごとに書いた assemble.py を共通にした。2026-12-03 のふり返り）。
# 使い方: python3 -I tools/page_assemble.py notes/outputs/<ページ>/page_template.html <出力のページ.html>
# 差し込みの印（パスはテンプレートのあるフォルダからの相対。外へ出るパスは断る）:
#   @@LINES:<ファイル>:<始め>-<終わり>@@  ファイルの行の範囲（1 から数え、終わりを含む）
#   @@FILE:<ファイル>@@                   ファイルの全体（末尾の改行も含める。heredoc の中に置き、直後に EOF を続ける）
#   @@TEXT:<ファイル>@@                   ファイルの全体から末尾の改行を除いたもの（期待する結果の表示に使う）
# テンプレートは notes/outputs/ の下に、出力は .html にだけ置ける。差し込みの残り（@@）があれば書かずに止まる。
import html
import pathlib
import re
import sys

if len(sys.argv) != 3:
    sys.exit(__doc__ or "使い方: python3 -I tools/page_assemble.py <テンプレート> <出力の .html>")
tpl = pathlib.Path(sys.argv[1]).resolve()
out = pathlib.Path(sys.argv[2])
if "/notes/outputs/" not in str(tpl):
    sys.exit(f"テンプレートは notes/outputs/ の下に置く（渡されたのは {tpl}）")
if out.suffix != ".html":
    sys.exit(f"出力は .html にする（渡されたのは {out}）")
base = tpl.parent


def src(name):
    p = (base / name).resolve()
    if base not in p.parents:
        sys.exit(f"差し込むファイルがテンプレートのフォルダの外にある: {name}")
    return p.read_text()


def esc(t):
    return html.escape(t, quote=False)


def lines(m):
    a, b = int(m.group(2)), int(m.group(3))
    got = src(m.group(1)).splitlines()
    if not (1 <= a <= b <= len(got)):
        sys.exit(f"行の範囲がファイルに無い: {m.group(0)}（{len(got)} 行）")
    return esc("\n".join(got[a - 1:b]))


t = tpl.read_text()
t = re.sub(r"@@LINES:([^:@]+):(\d+)-(\d+)@@", lines, t)
t = re.sub(r"@@FILE:([^@]+)@@", lambda m: esc(src(m.group(1))), t)
t = re.sub(r"@@TEXT:([^@]+)@@", lambda m: esc(src(m.group(1)).rstrip("\n")), t)
if "@@" in t:
    sys.exit("差し込みの印が残っている（印の書き誤り）。何も書かずに止まる")
out.write_text(t)
