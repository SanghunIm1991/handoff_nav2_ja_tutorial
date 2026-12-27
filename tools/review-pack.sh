#!/bin/bash
# /review-session で project-session-reviewer に渡す材料を、.git/review-session/ に書き出す（.git の中なのでコミットにも push にも入らない）。
# このレビュー役は Read・Grep・Glob だけで、Git を実行できず、作業フォルダの外（~/.claude）も読めないことがあるため。
# 使い方: tools/review-pack.sh <始点のコミット> [設定リポジトリ ~/.claude の始点のコミット]
#   始点は、セッションの最初の変更の 1 つ前のコミット。~/.claude を直していなければ、2 つ目は省く
# 書き出すもの: 始点から HEAD までの履歴と差分、未コミットの差分、状態と reflog、~/.claude で変えたファイルの全文の写し、操作の記録のひな形（commands.md）
# 前の材料が残っていれば止まる（消すのはユーザーに確かめてから）。既にあるファイルは変えない。
set -eu
[ $# -ge 1 ] && [ $# -le 2 ] || { echo "使い方: tools/review-pack.sh <始点のコミット> [~/.claude の始点のコミット]" >&2; exit 2; }
root=$(git rev-parse --show-toplevel); cd "$root"
conf="$HOME/.claude"
check(){ git -C "$1" merge-base --is-ancestor "$2" HEAD 2>/dev/null || { echo "始点 $2 が、$3 の HEAD の祖先のコミットではない" >&2; exit 2; }; }
check . "$1" "このリポジトリ"
[ $# -eq 1 ] || check "$conf" "$2" "~/.claude"
out="$(git rev-parse --absolute-git-dir)/review-session"
[ ! -e "$out" ] || { echo "前の材料が残っている（$out）。消してよいかを確かめてから、やり直す" >&2; exit 1; }
mkdir "$out"

# $1 = リポジトリ、$2 = 始点、$3 = ファイル名の頭
pack(){
  git -C "$1" log --stat --format=fuller "$2..HEAD" > "$out/$3_log.txt"
  git -C "$1" diff "$2" HEAD > "$out/$3_committed.diff"
  git -C "$1" diff HEAD > "$out/$3_uncommitted.diff"
  { echo "== status"; git -C "$1" status -sb; echo "== reflog"; git -C "$1" reflog -15; } > "$out/$3_state.txt"
}
pack . "$1" repo
if [ $# -eq 2 ]; then
  pack "$conf" "$2" config
  # レビュー役が読めない場所のファイルなので、差分だけでなく全文も写す（コミット済みの版）
  git -C "$conf" diff --name-only --diff-filter=d "$2" HEAD | while IFS= read -r f; do
    mkdir -p "$out/config_files/$(dirname "$f")"; git -C "$conf" show "HEAD:$f" > "$out/config_files/$f"
  done
fi
cat > "$out/commands.md" <<'MD'
# 実行した主な操作（会話の記録から書き写す。書き終えたら、この行の括弧を消す）
1. 読み取り・調査:
2. 変更したファイルと方法:
3. 点検のコマンドとその出力（push の前の点検を含む）:
4. 権限やフックで拒否された操作と、その後の対応:
5. ユーザーの承認の発言（そのまま）:
6. コミットと push:
MD
echo "書き出した: $out"
find "$out" -type f -printf '%s\t%P\n'
echo "次にすること: commands.md を埋めてから、レビュー役に渡す。終わったら、フォルダを消してよいかをユーザーに確かめる"
