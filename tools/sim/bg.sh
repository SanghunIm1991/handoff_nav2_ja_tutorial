#!/bin/bash
# node などを裏で起動し、PID で止め、残りを確かめるための作成時の確認用の道具（Nav2 のシミュレーションの全体は sim.sh）。
# ページごとに手で書いたスクリプトで起きた 3 点を、決まった形にしてある（2026-11-29、08 の確認）:
#   wait が裏の node まで待って止まらない → この道具は wait を使わない。待つのは呼び出し側の timeout つきのコマンドだけにする
#   _ros2_daemon を数えずに「残りなし」とした → leftover は、渡した名前に加えて常に _ros2_daemon を数える
#   やり直しで前回のログを上書きした → start は、同じ名前の前回のログを <名前>_<時刻>.log に移してから書く
#
# 使い方: tools/sim/bg.sh <作業フォルダ> <動作> [引数…]
#   start <名前> <コマンド…>  作業フォルダの env.sh だけを読み込んだまっさらな環境で、コマンドを裏で起動する。
#                             exec でつなぐので、<名前>.pid はコマンドそのものの PID になる。ログは <名前>.log。ros2 run は渡さない（stop が子の node に届かない）
#   stop <名前>               <名前>.pid の PID が start で起動したコマンドのままなら SIGINT を送り、30 秒まで止まるのを待つ
#   run <コマンド…>           同じ環境でコマンドを前で実行する（ros2 topic などは --no-daemon を付けて呼ぶ）
#   leftover [名前…]          名前（正規表現の部分）と _ros2_daemon を含むプロセスを表示する（この道具と呼び出し元のシェルは除く）
#   daemon-stop               同じ環境で ros2 daemon stop を実行する（run で --no-daemon を付け忘れたとき）
#
# env.sh が無ければ、apt の ROS 2 Jazzy と作業フォルダの直下の ws/install（あれば）を読み込み、
# ROS_DOMAIN_ID=${BG_DOMAIN_ID:-58}・LOCALHOST にして、ほかの ROS 2 のプロセスから分けたものを作る。
# 起動するもの・止め方は、使う前に承認の一覧に書く（CLAUDE.md の「役割分担」）。
set -u
self=$(readlink -f "$0")
usage(){ sed -n '8,15p' "$self"; exit 2; }
[ $# -ge 2 ] || usage
# 動作の名前と作業フォルダを、フォルダを作ったり env.sh を書いたりする前に確かめる
# （作業フォルダを付け忘れると、動作の名前がフォルダとして作られ、思わぬ場所に env.sh が書かれるため。2026-11-29 のセッションのレビュー）
case $2 in start|stop|run|leftover|daemon-stop) ;; *) usage;; esac
root=$(dirname "$(dirname "$(dirname "$self")")")
dir=$(realpath -m -- "$1"); act=$2; shift 2
case $dir/ in "$root"/notes/?*) ;; *) echo "作業フォルダは、リポジトリの notes/ の下にする（渡されたのは $dir）"; exit 2;; esac
mkdir -p "$dir"

if [ ! -f "$dir/env.sh" ]; then
  cat > "$dir/env.sh" <<ENV
source /opt/ros/jazzy/setup.bash
[ -f "$dir/ws/install/setup.bash" ] && source "$dir/ws/install/setup.bash"
export ROS_DOMAIN_ID=${BG_DOMAIN_ID:-58}
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
ENV
fi

# sim.sh と同じ。ps の一覧から、この道具とその祖先（呼び出し元のシェル）を除いてから探す（pgrep -f は呼び出し元に当たる）
showleft() {  # $1: 拡張正規表現
  local anc=" " p=$$ list
  while [ "${p:-1}" -gt 1 ]; do anc="$anc$p "; p=$(awk '/^PPid:/{print $2}' "/proc/$p/status" 2>/dev/null); done
  list=$(ps -eo pid=,args=)
  list=$(printf '%s\n' "$list" | while read -r pid args; do case "$anc" in *" $pid "*) continue;; esac; case "$args" in *bg.sh*|"ps -eo"*) continue;; esac; printf '%s %s\n' "$pid" "$args"; done | grep -E -- "$1")
  echo "${list:-残りのプロセスは無い}"
}

# プロセスの開始の時刻（/proc/<PID>/stat の 22 番めの欄）。PID が別のプロセスに使い回されると変わるので、持ち主の確かめに使う。
# 名前やコマンドの文字列で確かめると、同じ文字列を含む呼び出し元のシェルにも当たる（2026-11-29、この道具の確かめで SIGINT を自分のシェルに送った）
starttime(){ sed 's/.*) //' "/proc/$1/stat" 2>/dev/null | awk '{print $20}'; }

case $act in
  run)
    exec env -i HOME="$HOME" USER="$USER" PATH=/usr/bin:/bin TERM=dumb \
      bash -c 'source "$0"; exec "$@"' "$dir/env.sh" "$@" ;;
  start)
    [ $# -ge 2 ] || usage
    name=$1; shift
    case $name in *[!A-Za-z0-9_-]*|"") echo "名前は英数字・_・- だけにする"; exit 2;; esac
    [ -f "$dir/$name.pid" ] && kill -0 "$(cat "$dir/$name.pid")" 2>/dev/null && { echo "$name はまだ動いている（PID $(cat "$dir/$name.pid")）。先に stop する"; exit 1; }
    [ -f "$dir/$name.log" ] && mv "$dir/$name.log" "$dir/${name}_$(date +%Y%m%d%H%M%S).log"
    printf '%s\n' "$*" > "$dir/$name.cmd"
    # スクリプトの中で & で裏に回すと、bash が SIGINT と SIGQUIT を無視にし、stop の SIGINT が届かなくなるので、既定に戻す
    nohup env --default-signal=INT,QUIT "$self" "$dir" run stdbuf -oL -eL "$@" > "$dir/$name.log" 2>&1 &
    echo $! > "$dir/$name.pid"; starttime $! > "$dir/$name.start"
    echo "起動した: $name（PID $(cat "$dir/$name.pid")）" ;;
  stop)
    [ $# -eq 1 ] || usage
    name=$1
    case $name in *[!A-Za-z0-9_-]*|"") echo "名前は英数字・_・- だけにする"; exit 2;; esac
    pid=$(cat "$dir/$name.pid" 2>/dev/null); st=$(cat "$dir/$name.start" 2>/dev/null)
    case $pid in *[!0-9]*|"") echo "$name.pid の中身が PID の数字ではない。何も送らない"; exit 1;; esac
    # PID が別のプロセスに使い回されていても止めないよう、送る前に、開始の時刻が start のときと同じかを確かめる
    if [ -n "$pid" ] && [ -n "$st" ] && [ "$(starttime "$pid")" = "$st" ]; then
      kill -INT "$pid"
      timeout 30 bash -c "while kill -0 $pid 2>/dev/null; do sleep 0.5; done"
      if kill -0 "$pid" 2>/dev/null; then echo "$name はまだ動いている（PID $pid）。SIGTERM を送るかは、承認を得てから決める"; exit 1; fi
      echo "$name は止まった"; rm -f "$dir/$name.pid" "$dir/$name.start"
    else
      echo "$name.pid の PID は、start で起動したプロセスとして動いていない（開始の時刻が違うか、終わっている）。何も送らない"
    fi ;;
  leftover)
    pat=_ros2_daemon; [ $# -ge 1 ] && pat="$pat|$(IFS='|'; echo "$*")"
    showleft "$pat" ;;
  daemon-stop)
    "$self" "$dir" run ros2 daemon stop ;;
  *) usage ;;
esac
