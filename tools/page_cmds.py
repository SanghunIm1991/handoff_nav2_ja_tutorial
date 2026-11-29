# 教材のページ（HTML）のコマンドのブロック（<pre class="cmd">）を取り出し、画面なしで試せる行だけの bash の手順にして標準出力に出す。
# 読者がファイルを書くページで、heredoc のファイルとビルドが本文の字面のまま通るかを、直すたびに確かめるために使う
# （docs/verification_notes.md の「ページのコマンドを通す」。2026-11-29、08 の確認で作った）。
# 使い方: python3 -I tools/page_cmds.py <ページ.html> > notes/outputs/<ページ>/page_cmds.sh
#         env -i HOME="$PWD/notes/outputs/<ページ>/<空のフォルダ>" PATH=/usr/bin:/bin bash notes/outputs/<ページ>/page_cmds.sh
# 実行するのは、行の頭のコマンドが ALLOW にあり、つなぎ（; && || | $( `）を含まない行と、その行が始める heredoc の中身だけ。
# それ以外（sudo・ros2・rviz2・gz・つないだ行など）は実行せずに除き、標準エラーに一覧を出す。知らないコマンドは「実行しない」側に倒す
# （2026-11-29、除くものを列挙する初めの形では、字下げやつないだ行の ros2 launch・rviz2・gz を実行しうるとレビューで指摘された）。
# 確かめたのは「除いた行のほか」だけで、ページの全体ではない。新しいコマンドを使うページでは、実行してよいかを考えてから ALLOW に足す。
# heredoc の外の /tmp/ は $HOME/tmp/ に置き換える（作業用の一時フォルダを使わない決まり）。heredoc の中身は字面のまま通す。
# 出すスクリプトは、HOME が notes/outputs/ の下でなければ何もせずに止まる（HOME を置き換え忘れて本物のホームのファイルを上書きしないため）。
import html
import re
import sys

ALLOW = {"source", "mkdir", "cd", "cat", "colcon", "xacro", "check_urdf", "echo", "ls", "cp", "cmp", "diff"}
# ros2 のうち、node を起動しないもの（行の頭がこの形のときだけ実行する）
ALLOW_ROS2 = ("ros2 pkg create ",)
CHAIN = re.compile(r";|&&|\|\||\||\$\(|`")
HEREDOC = re.compile(r"<<-?\s*'?\"?(\w+)'?\"?")
GUARD = ('case "$HOME" in */notes/outputs/*) ;; '
         '*) echo "HOME が notes/outputs/ の下ではない（$HOME）。何もせずに止まる" >&2; exit 1;; esac')


def allowed(line):
    words = line.split()
    ok = bool(words) and (words[0] in ALLOW or line.startswith(ALLOW_ROS2))
    return ok and not CHAIN.search(HEREDOC.sub("", line))


def main(path):
    text = open(path, encoding="utf-8").read()
    out = ["set -e", GUARD, 'mkdir -p "$HOME/tmp"']
    skipped = []
    for block in re.findall(r'<pre class="cmd"><code>(.*?)</code></pre>', text, re.S):
        lines = html.unescape(block).split("\n")
        i = 0
        while i < len(lines):
            line = lines[i]
            m = HEREDOC.search(line)
            body = []
            if m:  # heredoc の中身を、終わりの行まで 1 つの塊として扱う
                j = i + 1
                while j < len(lines) and lines[j].strip() != m.group(1):
                    j += 1
                body = lines[i + 1:j + 1]
            if re.match(r"\s*# T\d", line) or not line.strip():
                out.append(line)
            elif allowed(line):
                out.append(line.replace("/tmp/", "$HOME/tmp/"))
                out.extend(body)
            else:
                skipped.append(line + (f"（heredoc の {len(body)} 行も除いた）" if body else ""))
            i += 1 + len(body)
    print("\n".join(out))
    print(f"実行せずに除いた行: {len(skipped)}", file=sys.stderr)
    for s in skipped:
        print("  " + s[:100], file=sys.stderr)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("使い方: python3 -I tools/page_cmds.py <ページ.html> > notes/outputs/<ページ>/page_cmds.sh")
    main(sys.argv[1])
