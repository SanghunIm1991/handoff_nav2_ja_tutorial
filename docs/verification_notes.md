# 調べ方と確かめ方の知見

公式の原稿を調べるとき（`CLAUDE.md` の「進め方」の 1）と、サンプルやツールの挙動を使い捨ての環境で確かめるとき（同じく 3）の注意。サイトには載せない（`_config.yml` の `exclude`）。

## 公式の文書を調べる

- docs.ros.org と docs.nav2.org は、本文を取得できないことがある。GitHub にある原稿（`ros2/ros2_documentation`・`ros-navigation/docs.nav2.org`）を読む。
- 原稿をまとめて調べるときは、`notes/repos/` の下の空のフォルダに `git clone --depth 1 --branch jazzy --filter=blob:limit=100k <URL>` で取得する。画像を除いて全文を検索でき、基にしたコミットも `git log -1` で分かる。ただし、この clone の中でコミットを対象に `git grep` を使うと、欠けている大きなファイル（画像など）を GitHub から 1 つずつ取りに行き、終わらない（2026-11-29 に 120 秒で時間切れになった）。検索は、`git ls-tree -r --name-only <コミット>` でファイル名を絞ってから、`git show <コミット>:<パス>` で取り出したファイルに対して行う。
- 読むファイルが少ないときや、`jazzy` のブランチが無いリポジトリ（`gazebosim/docs`・`MicrosoftDocs/WSL` など）は、`--branch` を付けずに `git clone --depth 1 --filter=blob:limit=100k --no-checkout <URL>` で取得し、`git ls-tree -r --name-only HEAD` で探して、`git show HEAD:<パス> > notes/sources/<ページ>/<名前>` で必要なファイルだけを書き出す。取得した原稿は `notes/repos/`（Git 管理外）に置き、同じ原稿は取り直さずに使い回す。作業用の一時フォルダ（`/tmp` の下）は PC の再起動で消えるので使わない（2026-11-22、再起動のたびに消え、原稿を 3 回取り直した）（2026-11-21 の環境構築では、書き出したファイルに `wsl_install.md` などの短い名前を付けた）。
- `notes/repos/docs.nav2.org` は作業ツリーの無い取得で、`ls` では空に見える。`git -C notes/repos/docs.nav2.org grep -n <語> HEAD -- '*.md'` で探し、`git show HEAD:<パス>` で読む（2026-11-28、`ls` と `grep` で 3 回空振りした）。
- Nav2 の節の振る舞い・parameter の持ち主・既定値は、Local Installation の章で clone した `~/nav2_ws/src/navigation2`（`jazzy`）のソースで確かめる。apt の版（1.3.14）と違いうるので、確かめた部分は `git diff 1.3.14 -- <パス>` で同じかを見る（05 の章はこの形で確かめた。2026-11-28 の 06 の章では、ここを見ずに「確かめていない」のまま書き、3 回のレビューで指摘された）。
- 写しや原稿を手元で探すときは、リポジトリ（`notes/sources/`・`notes/repos/`）の中だけを探す。`find /` のようにファイルシステム全体を探さない（ほかのプロジェクトやホームの設定まで調べる範囲が広がるため。2026-11-21 に一度行い、何も表示されないうちに止めた）。
- 要件や対応版は、検索の要約ではなく安定版の公式のページで確かめる。
- ページの元にした公式の文書とソースは、ページの出典と同じ版の写しを `notes/sources/<ページ>/` に残し、出どころを `notes/sources/README.md` に書く（作業用の一時フォルダ〈`/tmp` の下〉は PC の再起動で消え、後のレビューで照合できなくなるため）。レビューを頼むときは、この写しを照合に使わせる。
- 構成案の「調べて分かったこと」と、ユーザーへの問いの選択肢の理由には、根拠のファイルと行を添える。読んでいない部分からの見立ては「推測」と書く（2026-11-28、Dockerfile の段の名前だけから「既定の image に Gazebo が無い」と理由に書き、依存を読むと誤りだった）。「X は Y のため」と原因を書くときは、X を起こす分岐の条件の行を根拠に添える（Y が起きていることを確かめただけでは、原因の根拠にならない。2026-12-03、09 で「`kdl_parser` の警告は既定の 1 kg が入るため」と書き、警告の条件〈根の link に `inertial` の欄があるか〉を読んでいなかった）。作業計画の「今の状態」の「次は」に書く見込みも、原稿を読んでいなければ「推測」と書く（同じ日、前のセッションの申し送りの「09 は Gazebo を起動する」が原稿と違った）。
- GitHub の原稿へのリンクの実在は、`gh api "repos/<持ち主>/<リポジトリ>/contents/<パス>?ref=<コミット>" --jq .type` で確かめる（`file` が返ればよい）。`blob` の URL を `curl` で続けて問い合わせると、503 が返ることがある。

## 振る舞いの主張の一覧

ページを書くとき・精査するときに、`notes/sources/<ページ>/claims.md`（Git 管理外）を作る。本文で節・サーバー・道具の振る舞い（何を条件に何をするか、何を返すか、既定値）を述べた文を 1 つ残らず 1 行ずつ並べ、`| 節 | 主張（本文の要約） | 根拠（写しのファイル:行） | 1.3.14 との差 |` の表にする。根拠は `notes/sources/` に写したソース・設定・控えのログで、原稿の説明だけのものは「原稿のみ」と書いて、本文でもそう明記する。「1.3.14 との差」は、根拠のファイルについて `git -C ~/nav2_ws/src/navigation2 diff 1.3.14 -- <パス>` を見た結果（「無し」「書き方だけ」「あり: 中身」）を書く。全部の行の根拠と差の欄が埋まったら、レビューを頼む（`textbook-reviewer` は一覧に無い主張を挙げる）。2026-11-29 の 00〜05 の精査では、一覧を作らずに主張を洗い出したため、3 ページの通しのレビューで根拠の無い主張が毎回見つかり（`SingleTrigger` の誤りを含む）、版の差も 01 のレビューで言われるまで見ていなかった。

## ソースからのビルド

- Nav2 の全体（48 パッケージ）を `colcon build` でビルドすると、既定の並列では WSL のメモリを使い切って止まり、PC ごと固まることがある（2026-11-22）。`--parallel-workers 2` でも止まった。colcon の CMake のビルドは、`MAKEFLAGS` が無いと `-j<CPU の数>` で make を呼ぶので（`colcon_cmake/task/cmake/build.py`）、`--parallel-workers` はパッケージの中のコンパイルを絞らない。`MAKEFLAGS=-j1 colcon build --symlink-install --executor sequential` で通った（途中からの続きで約 1 時間半）。
- 全体のビルドが重いときの選択肢（2026-11-22 にユーザーと話し、ページの 4-5 節には 1 つめだけを書いた。2 つめと 3 つめは、次にビルドするときに選ぶ）:
  1. ビルドする量を減らす: `--packages-up-to <パッケージ名>`（ROS 2 の文書の workspace のチュートリアル）と `--cmake-args -DBUILD_TESTING=0`（colcon のチュートリアル）。時間は大きく減るが、重いパッケージが範囲に入れば `MAKEFLAGS` の絞りは要る。ビルドしなかったパッケージは apt の版が使われる。
  2. WSL のスワップを増やす: Windows の `%UserProfile%\.wslconfig` に `[wsl2]` と `swap=8GB` などを書き、`wsl --shutdown` で反映する（ユーザーが行う Windows の側の設定）。Microsoft の WSL の文書（`MicrosoftDocs/WSL` の `526e577`、`WSL/wsl-config.md`）では、既定は WSL のメモリが Windows のメモリの 50%、スワップが 25%。固まる代わりに遅くなる側に寄ると考えているが、スワップの出し入れが激しいとほとんど進まないので、確実ではない。ディスクを使う。`memory=` で WSL のメモリを増やすのは、Windows の側が重くなりうるので勧めない。
  3. 1 つずつビルドする今の形（`MAKEFLAGS=-j1 … --executor sequential`）。確実に通ったが、いちばん時間がかかる。
  後の章で自分のパッケージだけを overlay にするビルドは小さいので、全体のビルドが重いのは主に Local Installation の章だけ。
- 30 分を超えるビルドの間は、Claude はほかの作業を同時に進めない。進めるなら、理由を示して承認を得る（2026-11-22、ビルドの間にページの作成と別のコマンドを進め、PC が固まった）。
- 控えのファイルには出力の全体を保存し、画面には後から `head` などで絞って出す（`コマンド > 控え 2>&1; head 控え` の形）。`コマンド | head | tee 控え` の形だと、切った後ろ（最後の判定の行など）が控えに残らない（2026-12-03、09 の `gz sdf -k` の `Valid.` が控えから落ち、レビューで裏付けが無いと指摘された）。
- 確かめたときの表示（期待する結果に使うもの。ユーザーに貼ってもらったものと、Claude が実行したもの）と、確かめに使った道具（`run.sh` など）は、`notes/outputs/<ページ>/`（Git 管理外）に置く。ユーザーに貼ってもらった表示は、受け取ったらすぐに控え、PC 名とユーザー名のあるプロンプトの行は除く。ビルドの workspace のように再起動をまたいで残したいものも、`/tmp` の外に置く（2026-11-22、`/tmp` の rosdep の表示の控えと workspace が再起動で消えた）。

## パッケージの版

- ROS のパッケージを追加で入れる前に、`sudo apt update` と `sudo apt upgrade` で版をそろえる（ユーザーが行う）。前に入れた Nav2 の本体を更新しないまま `ros-jazzy-nav2-bringup` などを後から足すと、新しい版の bringup と古い版の本体が混ざることがある。bringup の launch とパラメータを古い本体で読むと、食い違いで起動に失敗しうる。
- 入れた後は、Nav2 の版が 1 つにそろっているかを確かめる（`nav2-minimal-tb*` は別のリポジトリなので版の系列が違ってよい）。

```bash
dpkg-query -W -f='${Version}\n' 'ros-jazzy-nav2-*' ros-jazzy-navigation2 | cut -d- -f1 | sort | uniq -c
```

## 起動して確かめる

- **道具**: Quickstart のシミュレーション（`tb3_simulation_launch.py`）の起動・初期位置・停止は、`tools/sim/sim.sh`（使い方はファイルの冒頭）を使う。承認を求める一覧も、このスクリプトの動作（`start`・`initpose`・`run`・`stop`）で書く（`wait` と `leftover` は読むだけなので、承認は要らない）。`run` で動かした node が残っていないかは、`sim.sh <作業フォルダ> leftover <名前…>` で確かめる（`pgrep -f` は、名前を含む呼び出し元のシェルの行に当たり、2026-11-28 に 2 回「残りあり」と誤った）。`stop` で止まらなかったときは、SIGTERM を送るかを、承認を得てから決める。スクリプトの中で `&` で裏に回すと、bash が SIGINT と SIGQUIT を無視にして `stop` が効かなくなるので、`env --default-signal=INT,QUIT` で戻してある（2026-11-28、これが無い版で SIGINT が届かず、SIGTERM で止めた）。
- **node を個別に起動する道具**: Nav2 のシミュレーションの全体ではなく、node を 1 つずつ起動して確かめるとき（07・08 のページの形）は、`tools/sim/bg.sh`（使い方はファイルの冒頭）を使う。承認を求める一覧も、この道具の動作（`start <名前> <コマンド>`・`stop <名前>`・`run <コマンド>`・`daemon-stop`）で書き、`start` と `run` は中のコマンドまで書く（どちらも渡したコマンドを何でも実行する作りなので）。`leftover` は読むだけなので、承認は要らない。同じ理由で、`bg.sh` を権限の許可（`permissions.allow`）にワイルドカードで足さない。作業フォルダは、リポジトリの `notes/` の下にだけ置ける。ページごとに手で書いたスクリプトでは、`wait` が裏の node まで待って止まらない・daemon を数えない・やり直しでログを上書きする、が起きた（2026-11-29、08）。`start` に渡す node は、`ros2 run` ではなく実行ファイル（`/opt/ros/jazzy/lib/<パッケージ>/<node>`）を直接書く。`ros2 run` は SIGINT を受けても、子の node にも同じ SIGINT が届く（端末の Ctrl+C の形）前提で待ち続けるので、`stop` が `ros2 run` の PID だけに送ると、子も親も止まらない（`ros2run/api` の 68〜69 行。2026-12-03、09 で `stop` を送った `joint_state_publisher` が止まらず、承認を得て、`ros2 run` で起動した 3 つの node の本体の PID に SIGINT を送った）。`stop` が「まだ動いている」で終わったら、承認の一覧の次の `start` に進まず、報告して承認を待つ（2026-12-03、09 で止まらないまま次の node を起動し、2 つの node が同じ topic を約 2 分配った。セッションのレビューの中の指摘）。
- **起動の形**: `ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST` を付け、ログは `stdbuf -oL -eL` で行ごとに出す（`timeout` で止めたときの出力の欠けを防ぐ）。止めるときは `pkill -f` ではなく PID で止める。
- **Gazebo は画面なしで動かす**: `gz sim -s` と、手で起動する `parameter_bridge` で確かめる。`GZ_IP`・`GZ_PARTITION`・`ROS_DOMAIN_ID` で、ほかのプロセスと分ける。Nav2 の `tb3_simulation_launch.py` は `headless` の既定が true（Gazebo の画面が出ない）。First-Time Robot Setup Guide の `display.launch.py`（10 から）は、Gazebo のサーバーとブリッジを `GzServer`・`RosGzBridge` で 1 つの container（`component_container`）に入れて起動する。この形を確かめるときは、launch から画面の 2 つ（`gz sim -g` と RViz2）だけを外した写しを `bg.sh` で起動する（2026-12-16、10）。ログには Gazebo の `[Err]` の行も出るので、結果を書く前に `grep -n -m5 '\[Err\]\|\[Wrn\]' <ログ>` で確かめる（同じ日、車輪の joint が固定に置き換えられた `[Err]` を見落とし、「原因は未確定」と記録した。セッションのレビューの中の指摘）。
- **WSL の壁時計**: 約 36 秒ごとに約 3.6 秒進むことがある。経過時間は STEADY_TIME で測り、ログの時刻の飛びを node の停止と取り違えない。Nav2 は TF の時刻と `use_sim_time` に敏感なので、特に注意する。
- **Gazebo の導入後**: `gz` が見つからないときは `source` をやり直す。vendor パッケージの中身は `find` ではなく `dpkg -L` で探す。
- **裏で起動したときの待ち方**: `source /opt/ros/jazzy/setup.bash` に十数秒かかることがある。ログを見張る処理を別に動かすときは、ログと PID のファイルができるのを待ってから見張る（先に見張ると、ファイルが無いまま終わる）。
- **裏で起動して完了を待つ形**: `nohup … > launch.log 2>&1 &` は単独の行にして `echo $! > launch.pid` で PID を残す（`cd … && … && nohup … &` のようにつなぐと、つないだ全体が子シェルとして裏に回り、残る PID が `ros2 launch` のものにならない）。ログの行を待つときは `timeout <秒> grep -m1 -E "<行>" <(tail -n +1 -F launch.log)` の形にする（`tail -f … | grep -m1` は、行を見つけた後も `tail` が終わらず、コマンドが止まる。2026-11-28、これで初期位置が遅れて移動の側の起動が打ち切られた）。
- **Claude のシェルの環境**: Claude Code は、起動したターミナルの環境変数を引き継ぐ。workspace（`~/nav2_ws` など）を `source` したターミナルから Claude Code を起動すると、その後の `source /opt/ros/jazzy/setup.bash` の上でも workspace の側が使われる（2026-11-22、apt の Nav2 で起動したつもりが、ビルドした Nav2 で起動していた。この回の原因が workspace を読み込んだターミナルからの起動だったことは推定）。apt の版で確かめるときは、`env -i HOME="$HOME" PATH=/usr/bin:/bin bash -c 'source …; …'` のように環境を空にしてから読み込む（`notes/outputs/04_navigation_concepts/run.sh` の形）。確かめる前に `echo $AMENT_PREFIX_PATH` で、何が読み込まれているかを見る。
- **起動の承認の記録**: QA 表には、承認の問いの行（示した一覧・止め方・危険度・選択肢と、返事の原文）を、確かめた結果の行とは別に書く（2026-11-28 まで 2 回、結果の行に「承認した一覧で確かめた」とだけ書き、レビューで指摘された）。結果の行の、何がどう止まったか・かかった時間は、承認の一覧（予定）ではなく、控えのログの時刻と終わり方の表示（`signal_handler`・`timeout` の終了など）から書く（2026-11-28、07 で「`timeout` で止まった」と書いたが、ログでは `run.sh` の `kill -INT` だった）。
- **ros2 の daemon**: 確かめで `ros2 topic`・`ros2 node` などを使うときは、`--no-daemon` を付けるか（`bg.sh` の `run` で呼ぶときも同じ）、承認の一覧に `ros2 daemon stop`（起動したときと同じ `ROS_DOMAIN_ID`）と、`_ros2_daemon` が残っていないかの確かめを入れる。最後の残りの確かめは、起動した node だけでなく `_ros2_daemon` も数える（2026-11-29、08 で `--no-daemon` を付けずに `ros2 topic echo` を使い、daemon を数えないまま「残りのプロセスは無い」と記録した。後で確かめると残っていなかった）。`pgrep -af` は呼び出し元のシェルの行にも当たるので、その行を除いて読む。
- **止める処理の試し**: PID を取り違えたときに送らないことを試すときは、自分で起動した使い捨てのプロセス（`sleep` など）の PID を使い、自分のシェルなど生きている無関係のプロセスの PID を使わない（2026-11-29、`bg.sh` を作る途中で、取り違えの試しに確かめのコマンドのシェル自身の PID〈`$$`〉を書き、持ち主の確かめが甘かったため、そのシェルに SIGINT を送った。呼び出し元のシェルに当たる罠は、2026-11-28 に上の「道具」の項目に書いてあった）。
- **Nav2 の起動の完了**: `lifecycle_manager_localization` と `lifecycle_manager_navigation` の 2 つが `Managed nodes are active` を出せば完了。移動の側は、初期位置を与えるまで完了しない。与えないまま、移動の側の `Starting managed nodes bringup` から約 80 秒前後たつと `Aborting bringup.` で打ち切られる（1.3.14 で 78〜85 秒を観測。WSL の壁時計で測った値なので揺れる）。画面なしで確かめるときは、位置の推定の側の完了を待って、すぐに `/initialpose` を送る。
- **「topic が見つからない」は不在の根拠にならない**: `ros2 topic echo` の `WARNING: topic [/…] does not appear to be published yet` は、その時点で topic を見つけられなかったという表示で、何も配られていないことの根拠にならない（2026-11-29、08 でこの表示を「`/tf` に何も配られない」の根拠にして、レビューで高の指摘になった。同じ間の `ros2 topic list` には `/tf` があった）。「配られない」と書くときは、ソースの配る処理の条件か、`ros2 topic list --no-daemon --spin-time 10` と `ros2 topic echo` を十分な時間つないだ控えで確かめる。
- **topic の一覧の取りこぼし**: `ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST` のもとで `ros2 topic list` を既定のまま実行すると、Nav2 の container の中の node の topic が抜け、11 個だけだった。`ros2 topic list --no-daemon --spin-time 10` では 76 個出た。daemon を使わないことと待ち時間を延ばすことのどちらが効いたか、既定の discovery の設定でも起きるかは、切り分けていない。
- **止めたときの異常終了**: SIGINT で止めると、Nav2 の container が `SIGSEGV`・`exit code -6` を出して終わる（1.3.14 で 2 回とも）。プロセスは残らない。止めた後は、`gz sim`・`component_container`・`parameter_bridge`・`robot_state_publisher`・`rviz2` が残っていないかを確かめる。`ros2 node list` などが裏で起動する `_ros2_daemon` は残る作りなので、確かめた後に要らなければ、起動したときと同じ `ROS_DOMAIN_ID` を付けて `ros2 daemon stop` で止める（2026-11-21 の確認では、次のセッションの時点で残っていなかった）。
- **GzServer の container の止まり方とログの量**: `bg.sh` の `stop` で `ros2 launch` に SIGINT を送ると、`component_container`（Gazebo のサーバーとブリッジ）は止まらず、launch が SIGTERM を送り、10 秒後に SIGKILL で止めた（2026-12-16、10。`notes/outputs/10_setup_odom_gz/bg/sim.log` の末尾）。プロセスは残らなかった。また、Gazebo が同じ警告を物理の 1 歩ごとに出すと、ログは数分で 150 MB を超える（同じ日、約 4 分で 165 MB）。ログを開くときは `grep -m` か `head` で絞り、確かめが終わったら停止を早めにする。
- **言語の取り違え**: rclpy の node は `qos_overrides.*` の parameter を宣言しない（C++ の node だけ）。`ros2 param list` の期待する結果で、言語を取り違えない。

## ページのコマンドを通す

読者がファイルを書くページは、書いた後と直すたびに、`tools/page_cmds.py`（使い方はファイルの冒頭）でページのコマンドのブロックを取り出し、ホームを `notes/outputs/<ページ>/` の下の空のフォルダに置き換えた環境で通す（出したスクリプトは、ホームが `notes/outputs/` の下でなければ止まる）。heredoc で書き出したファイルは、ページを作るときに差し込んだ写し（08 では `notes/outputs/08_setup_urdf/page_files/`）と `cmp` で比べる。ページを直したら、写しも合わせて直す。道具が実行するのは、決めたコマンド（`mkdir`・`cat`・`colcon`・`xacro`・`ros2 pkg create` など。道具の `ALLOW`）だけの行と、その行が始める heredoc の中身だけで、`sudo`・node の起動・RViz2・Gazebo・つないだ行などは実行せずに除く。確かめたのは除いた行のほかだけで、報告と冒頭の注記でもその範囲で書く（除いた行は道具が標準エラーに出す）。heredoc の中身は字面のまま通し、外の `/tmp/` だけを `$HOME/tmp/` に置き換える。2026-11-29、08 でこの形を使い、直すたびに数十秒で、ファイルの字面とビルドが通ることを確かめられた。

ページに載せるコードと表示は、手で写さず、`notes/outputs/<ページ>/page_template.html` に差し込みの印を書いて、`tools/page_assemble.py`（使い方はファイルの冒頭）で、確かめたファイルと控えから組み立てる。heredoc の中身もこの道具で差し込むので、上の `cmp` の照合と組み合わせると、ページのファイルと確かめたファイルが同じだと言える（08・09 でページごとに書いた道具を、2026-12-03 に共通にした）。

## CSS を直したとき

- `pages-html-page` スキルの `static-checks.sh` は、ページの `<style>` だけを見る。`assets/site.css` のクラスは、すべてのページと Markdown の枠（`_layouts/`）を横断して、使われているかを確かめる（使われていないクラスは消す）。

```bash
for c in $(perl -0777 -pe 's{/\*.*?\*/}{}gs; s/\{[^}]*\}/ /g' assets/site.css | grep -oE '\.[A-Za-z][A-Za-z0-9_-]*' | sed 's/^\.//' | sort -u); do grep -qE "class=\"([^\"]* )?$c( [^\"]*)?\"" *.html _layouts/*.html || echo ".$c"; done
```

- 見た目を変えるつもりの無い整理（ファイルへの切り出しなど）では、前後の CSS を「セレクタ | 宣言」の 1 件ずつに分解して比べ、違いが意図したものだけかを確かめる（2026-11-21 の切り出しでは、Quickstart の 223 件が一致した）。
- 色を変えたら、ライトとダークの両方で、文字と背景の主な組み合わせのコントラスト比を計算する（本文 4.5 以上、線や枠 3 以上）。

## ファイルを書き換える道具の注意

- `perl -i` の中で、ほかのファイルを `<>` で読まない。`-i` はその読み込みにも効き、読んだファイルまで書き換えてしまう（2026-11-21、CSS の断片のファイルをページの中身で上書きし、2 つのページを空にした）。ほかのファイルの中身は、Python などで明示的に開いて読む。
- 差し込む断片のファイルは、差し込む前に中身（行数・先頭・混ざってはいけないものの有無）を確かめる。書き換えた後は、変えるつもりの無い部分に差が無いことを `diff` で確かめてから、次へ進む。
- コミットの前に `git diff --stat` を見て、意図しない行の削除が無いかを確かめる。確かめる前にコミットまで続けて実行しない（2026-11-21、用語集の並べ替えで行を 1 つ消したまま、続けてコミットした）。
- HTML の中の `&&` を `&amp;&amp;` に直すときは、前後の空白を消さない。直した後は、コマンドの箱の行を公式の写しの行と空白をそろえて突き合わせる（2026-11-21、`echo ${…}` の空白を消し、環境構築の 4 節のコマンドが動かない形になった。公開前のレビューで見つかった）。
- `git restore` などで作業中の変更を捨てる前に、捨てる対象を `notes/outputs/` などの消えない場所に写しておく（捨てた後では戻せないため）。

## 図と作業の環境

- **フックを試すとき**: 一時フォルダの写しのリポジトリで試すときは、基準のコミットを先に作り、その後で `git config core.hooksPath tools/git-hooks` を有効にする（`--no-verify` を使わずに済む）。場合ごとに写しを作り直し、`git reset --hard` などで戻さない。

- **`sudo` の手順**: Claude Code のプロンプトの `!` で実行するコマンドはパスワードを打ち込めないので、`sudo` は止まる（`a terminal is required to read the password`）。`sudo` の手順は、ユーザーに別の Ubuntu のターミナルで実行してもらい、表示を貼ってもらう。`sudo` の要らない `rosdep update` も、外部から取得してホームに書き込むので読み取りではない。Claude が実行するときは、その都度、目的・内容・危険度を示して承認を得る。

- **SVG の図**: WSL にはレンダラが無いので、生成スクリプトと機械の点検で作る（`learning-text-authoring` スキル）。目視はユーザーに頼む。
- **Bash の作業フォルダ**: `/add-dir` で足したフォルダへ `cd` すると、今いるフォルダがそこに残る。`git -C` や絶対パスで操作する。
