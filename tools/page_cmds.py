# 教材のページ（HTML）のコマンドのブロック（<pre class="cmd">）を取り出し、画面なしで試せる行だけの bash の手順にして標準出力に出す。
# 読者がファイルを書くページで、heredoc のファイルとビルドが本文の字面のまま通るかを、直すたびに確かめるために使う
# （docs/verification_notes.md の「ページのコマンドを通す」。2026-11-29、08 の確認で作った）。
# 使い方: python3 -I tools/page_cmds.py <ページ.html> > <作業フォルダ>/page_cmds.sh
#         env -i HOME=<作業フォルダ>/home PATH=/usr/bin:/bin bash <作業フォルダ>/page_cmds.sh
# 除く行: `# T<番号>` の印、sudo（読者の環境を変える）、ros2 launch・ros2 run・ros2 topic（node の起動。承認が要る）。
# 除いた行は、標準エラーに数と頭の部分を出す。確かめたのは「除いた行のほか」だけで、ページの全体ではない。
# /tmp/ に書く行は、$HOME/tmp/ に置き換える（作業用の一時フォルダを使わない決まり）。
import html
import re
import sys

SKIP = re.compile(r"(sudo |ros2 launch|ros2 run|ros2 topic)")


def main(path):
    text = open(path, encoding="utf-8").read()
    out = ["set -e", "mkdir -p \"$HOME/tmp\""]
    skipped = []
    for block in re.findall(r'<pre class="cmd"><code>(.*?)</code></pre>', text, re.S):
        for line in html.unescape(block).split("\n"):
            if re.match(r"# T\d", line):
                continue
            if SKIP.match(line):
                skipped.append(line)
                continue
            out.append(line.replace("/tmp/", "$HOME/tmp/"))
    print("\n".join(out))
    print(f"除いた行: {len(skipped)}", file=sys.stderr)
    for s in skipped:
        print("  " + s[:80], file=sys.stderr)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__ or "使い方: python3 -I tools/page_cmds.py <ページ.html>")
    main(sys.argv[1])
