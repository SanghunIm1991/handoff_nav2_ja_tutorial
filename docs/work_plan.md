# 作業計画

この教材を作り進めるための計画。サイトには載せない（`_config.yml` の `exclude`）。決まりは `CLAUDE.md`、判断の経緯は `docs/qa_log.md` にある。

## 到達点

この教材を最後まで進んだ読者は、次のことができる。範囲（何を書くか）を決めるときの基準にする。見直したら QA 表に記録する。読者を迎えるまで（`CLAUDE.md` の「当面と読者を迎える時期」）は、サイトのトップに載せない。

1. シミュレーションの TurtleBot 3 を Nav2 で目的地まで動かせる
2. Nav2 を構成する部品（地図・自己位置推定・costmap・planner（経路計画）・controller（経路追従）・behavior tree）が何をしているかを説明できる
3. パラメータを変えて、ロボットの動きを意図どおりに調整できる
4. Python から Nav2 に指示を出すプログラムと、C++ の簡単なプラグインを書ける
5. 自分のロボットに Nav2 を組み込むための設定（URDF・tf・odometry・センサー・外形）を、公式の手引きに沿って行える（公式の First-Time Robot Setup Guide と同じ `sam_bot` で練習する）

## 範囲と順番

最初の一区切り。元にする公式のページは `jazzy` ブランチ。

| 順 | ページ | ファイル | 元にする公式のページ | 主に当たる到達点 | 状態 |
| --- | --- | --- | --- | --- | --- |
| 0 | 環境構築（WSL2 → Ubuntu 24.04 → ROS 2 Jazzy） | `00_setup.html` | なし（ROS 2 の公式の導入手順と WSL の公式の文書を基にする） | 1 | レビュー済み（ユーザーの確認待ち） |
| 1 | Quickstart | `01_quickstart.html` | Getting Started / Quickstart | 1 | レビュー済み（ユーザーの確認待ち） |
| 2 | Local Installation | `02_local_installation.html` | Getting Started / Build and Install / Local Installation | 1 | レビュー済み（ユーザーの確認待ち） |
| 4 | Navigation Concepts | `04_navigation_concepts.html`（2026-11-28 に `03_` から改めた） | Getting Started / Navigation Concepts（下位 5 ページを 1 枚にまとめた） | 2 | レビュー済み（ユーザーの確認待ち） |

2 つめの区切り（2026-11-28 に決めた。公式の `docs/.nav.yml` の Getting Started の残り）。

| 順 | ページ | ファイル | 元にする公式のページ | 主に当たる到達点 | 状態 |
| --- | --- | --- | --- | --- | --- |
| 3 | Dev Container | `03_devcontainer_guide.html`（2026-11-28 に足した。このとき Navigation Concepts を `04_navigation_concepts.html` に改めた） | Getting Started / Dev Container | 1 | レビュー済み（ユーザーの確認待ち。Docker が未導入のため、3-1 節のほかは想定） |
| 5 | Nav2 Behavior Trees | `05_nav2_behavior_trees.html` | Getting Started / Nav2 Behavior Trees の `index.md`・Nav2 に特有の節・既定の木の詳しい説明 | 2 | レビュー済み（ユーザーの確認待ち） |
| 6 | 用意されている木（Provided Nav2 Behavior Trees） | `06_provided_behavior_trees.html` | Getting Started / Nav2 Behavior Trees の `trees/` の 7 本（Navigate To Pose は 1 枚めの 5 節で読み、2 枚めの表では 1 枚めへ送る） | 2 | レビュー済み（ユーザーの確認待ち） |

3 つめの区切り（2026-11-28 に決めた。Configuration & Development の First-Time Robot Setup Guide の Jazzy 向け〈新しい Gazebo の側〉の 9 ページを、公式と 1 対 1 で置く。Gazebo Classic の側のページは扱わない。案内の 2 ページ〈`first_time_robot_setup_guide/index.md`・`gazebo/index.md`〉は、7 の冒頭で扱う）。ファイル名は原稿のファイル名から付ける。原稿が使う `sam_bot_description` は `ros-navigation/navigation2_tutorials` の `jazzy` ブランチにある。

| 順 | ページ | ファイル | 元にする公式のページ | 主に当たる到達点 | 状態 |
| --- | --- | --- | --- | --- | --- |
| 7 | Setting Up Transformations | `07_setup_transforms.html` | First-Time Robot Setup Guide / Setting Up Transformations（と案内の 2 ページ） | 5 | レビュー済み（ユーザーの確認待ち） |
| 8 | Setting Up The URDF | `08_setup_urdf.html` | 同 / Setting Up The URDF | 5 | レビュー済み（ユーザーの確認待ち。RViz2 とスライダーの窓の見え方は想定） |
| 9 | Setting Up The SDF | `09_setup_sdf.html` | 同 / Setting Up The SDF - Gazebo | 5 | レビュー済み（ユーザーの確認待ち。RViz2 とスライダーの窓の見え方は想定） |
| 10 | Setting Up Odometry | `10_setup_odom_gz.html` | 同 / Setting Up Odometry - Gazebo | 5 | 構成案を作り、確かめの途中 |
| 11 | Smoothing Odometry using Robot Localization | `11_setup_robot_localization.html` | 同 / Smoothing Odometry using Robot Localization | 5 | 未着手 |
| 12 | Setting Up Sensors | `12_setup_sensors_gz.html` | 同 / Setting Up Sensors - Gazebo | 5 | 未着手 |
| 13 | Mapping and Localization | `13_mapping_localization.html` | 同 / Mapping and Localization | 5・2 | 未着手 |
| 14 | Setting Up the Robot's Footprint | `14_setup_footprint.html` | 同 / Setting Up the Robot's Footprint | 5 | 未着手 |
| 15 | Setting Up Navigation Plugins | `15_setup_navigation_plugins.html` | 同 / Setting Up Navigation Plugins | 5・3 | 未着手 |

書く順番は Quickstart を先にし、HTML のページの器をそこで決める。読む順番は表のとおり環境構築が先。ROS 2 の基礎は独立したページを作らず、各ページで初めて使う場面で説明する（`CLAUDE.md` の「内容の方針」）。一区切りの後の範囲は、公式の原稿の `docs/.nav.yml` の並びを基本にし、到達点で過不足を見て、区切りごとにユーザーに確かめてこの表に足す（2026-11-28）。2 つめの区切りより後は、Configuration & Development を公式の順（First-Time Robot Setup Guide → Navigation Plugins → Configuration Guide → Tuning Guide → Simple Commander API）に進める予定で、Tutorials は関係する章の後に差し込む。

今の状態（2026-12-16）: 最初の一区切りの 4 ページと Dev Container の章を Pages に載せた（push の状態は `git status` で確かめる）。Nav2 Behavior Trees は 2 ページに分けると決め（QA 表の 2026-11-28 の構成案の行）、1 枚め `05_nav2_behavior_trees.html` の実習（`behavior_tree` の欄で木を切り替える）を画面なしで確かめた（結果は QA 表の「Nav2 Behavior Trees の確認」の行、表示の控えは `notes/outputs/05_nav2_behavior_trees/` の `launch.log`・`goal_*.txt`）。`05_nav2_behavior_trees.html` を書き、2 回のレビューに対応した（QA 表の「Nav2 Behavior Trees のレビュー」の行）。シミュレーションを起動して確かめるときは `tools/sim/sim.sh`（`docs/verification_notes.md` の「起動して確かめる」）を使い、承認の一覧もその動作で書く。2 枚め `06_provided_behavior_trees.html` は、構成案を決め（下の「2 枚めの構成案」）、3 節の実習（`navigate_through_poses` に経由点を送る）を画面なしで確かめ（QA 表の「用意されている木の確認」の行、控えは `notes/outputs/06_provided_behavior_trees/`）、書き、2 回のレビューに対応した（QA 表の「用意されている木のレビュー」の行）。これで 2 つめの区切り（Getting Started の残り）を書き終えた。3 つめの区切り（First-Time Robot Setup Guide の 9 ページ）の範囲を決め、範囲と順番の表に足した（QA 表の 2026-11-28 の「3 つめの区切りの範囲」の行）。7 `07_setup_transforms.html` は、構成案を作り（下の「First-Time Robot Setup Guide の構成案」）、3 節の実習を画面なしで確かめ（QA 表の 07 の「確認」の行、控えは `notes/outputs/07_setup_transforms/`）、書き、2 回のレビューに対応した（QA 表の 07 の「レビュー」の行）。2026-11-28〜29 に、ユーザーの指示で 07 と 06 を Opus で精査した（主張を原稿・REP・Nav2 のソースに当て直し、通しのレビューにも対応した。QA 表の「精査」の行）。06 の誤りは、節の振る舞いを公式の説明のまま書き、Jazzy の版のソースで確かめていなかった所に集まっていた。2026-11-29 に、ユーザーの指示で 00〜05 も同じやり方で精査した（QA 表の 2026-11-29 の「05 以前のページを … 精査するか」の行から後）。04・05・01 を直して通しのレビューに対応し、02・03・00 は直すところが無かった。根拠の写しは `notes/sources/<ページ>/src_jazzy/`。同じ日のセッションのレビューとふり返りで、振る舞いの主張を `notes/sources/<ページ>/claims.md` の表にする手順（`docs/verification_notes.md` の「振る舞いの主張の一覧」）と、用語集の点検（`tools/glossary_check.py`。pre-commit の知らせ）を足した。8 `08_setup_urdf.html` は、構成案を作り（上の「8 枚め」）、node の起動の承認を得て画面なしで確かめた（QA 表の「08 の確認」の行、控えは `notes/outputs/08_setup_urdf/`）。本文を書きながら `notes/sources/08_setup_urdf/claims.md` を作り、2 回のレビューに対応した（QA 表の「08 の執筆」「08 のレビュー」の行）。同じ日のセッションのレビュー（2 回）とふり返りで、node を個別に起動する道具 `tools/sim/bg.sh` と、ページのコマンドを通す道具 `tools/page_cmds.py` を足した（使い方は `docs/verification_notes.md` の「起動して確かめる」と「ページのコマンドを通す」）。2026-12-03 に、9 `09_setup_sdf.html` の構成案を作り（上の「9 枚め」。原稿の 9 は Gazebo を起動しないと分かった）、node の起動の承認を得て画面なしで確かめた（QA 表の「09 の確認」の行、控えは `notes/outputs/09_setup_sdf/`）。車輪の joint を `continuous` にすると決めた。同じ日に `09_setup_sdf.html` を書き、2 回のレビューに対応した（QA 表の「09 のレビュー」の行）。2026-12-15〜16 に、10 `10_setup_odom_gz.html` の構成案を作り（上の「10 枚め」）、原稿どおりの workspace のビルドと検査を通し（`notes/outputs/10_setup_odom_gz/run_build.sh`）、起動の承認を得て画面なしで一部を確かめた（QA 表の 2026-12-16 の「10 の確認」の行）。`/demo/odom` が届かなかったのは、09 で決めた車輪の `continuous` を Gazebo の物理が固定の joint にしたためと推測し（QA 表の 2026-12-16 の補記の行）、10 では車輪の joint を `revolute` に書き換えさせると決めた（同じ日の「車輪の joint の扱い」の行）。次は、10 の workspace をそう変えて、承認の一覧を示し直してから起動し直し、`/demo/odom` が出るかと、`/demo/cmd_vel` で動かしたときの `wheel_separation` の 0.4 と車輪の間隔 0.36 のずれを、真の位置と比べて確かめる。そのあと `wheel_separation` の扱いをユーザーと決めて、ページを書く。確認待ちの一覧と「Pages に載せた後に確かめること」には、ユーザーの印や指摘はまだ無い。

## 環境構築の構成案

元にする公式の文書（どれも CC BY 4.0。WSL のコードは MIT）:
- ROS 2: `ros2/ros2_documentation` の `jazzy`（`bb5ba42`、2026-11-19）の `source/Installation/Ubuntu-Install-Debs.rst` と、差し込まれる `_Ubuntu-Set-Locale.rst`・`_Apt-Repositories.rst`・`_Apt-Upgrade-Admonition.rst`
- Gazebo: `gazebosim/docs`（`93e26c0`、2026-11-19）の `common/ros_installation.md`
- WSL: `MicrosoftDocs/WSL`（`526e577`、2026-11-06）の `WSL/install.md`・`WSL/tutorials/gui-apps.md`

| 節 | 中身 |
| --- | --- |
| 冒頭 | 注記（公式の手順を基にした想定。出典。Jazzy が前提）。待ち時間が長いので、先に済ませておく章であること |
| 0. 学習目標と完了条件 | talker と listener がやり取りし、Gazebo が起動できる |
| 1. 全体像 | Windows 11 → WSL2 → Ubuntu 24.04 → ROS 2 Jazzy → Gazebo Harmonic の重なり。Nav2 は Quickstart の章で入れる |
| 2. WSL2 と Ubuntu 24.04 を入れる | 管理者の PowerShell で `wsl --install -d <名前>`。画面のアプリ（WSLg）と GPU のドライバ。Ubuntu を直接入れた PC では飛ばす |
| 3. Ubuntu を最新にし、locale を確かめる | — |
| 4. ROS 2 のリポジトリを足す | universe、`ros2-apt-source` |
| 5. ROS 2 Jazzy と開発の道具を入れる | `ros-jazzy-desktop`。`ros-dev-tools`（colcon・rosdep・vcstool。何のための道具で、どの章で使うかを書く） |
| 6. 環境を読み込む | `source` の意味。`~/.bashrc` に書き足すと楽になることと、書き足さない理由（ほかのプロジェクトや版との混ざり） |
| 7. 動作を確かめる | T1 で talker、T2 で listener |
| 8. Gazebo を入れて確かめる | `ros-jazzy-ros-gz` |
| 9. 製品に組み込むなら | 開発の PC（WSL）とロボットの PC（Ubuntu を直接、arm64 のことも）の違い。Jazzy のサポート期限（2029 年 5 月）を製品の計画に入れる |

## Dev Container の構成案

元にする公式のページ: Getting Started / Dev Container（`index.md` と `devcontainer_guide.md`。`jazzy`、`b22554c`）。Docker の導入は Build and Install / Docker Installation（同じコミット）の要点だけを使う。照合に使う設定: `ros-navigation/navigation2` の `jazzy`（`c7046550`）の `.devcontainer/` と `Dockerfile`。前提: Local Installation のページ（`~/nav2_ws/src/navigation2` を clone 済み）。

調べて分かったこと（構成に効くもの）:
- 既定の `devcontainer.json` は `Dockerfile` の `dever` の段を使い、`ghcr.io/ros-navigation/navigation2:jazzy` を `cacheFrom` にする。`dever` の元の `builder` の段は、underlay（`nav2_minimal_turtlebot_simulation`）と overlay の依存を rosdep で入れるので、Gazebo（`ros_gz_sim` の依存）は image に入りうる（未確認）。ただし既定の `devcontainer.json` には画面を出すための設定が無く、画面を見る `visualizer` の段は Gazebo Classic（gzweb・`gzserver`）を前提にしている。
- `onCreateCommand` で、container の中の overlay（`/opt/overlay_ws`）の全体をビルドする。初回は 30 分を超えうる。overlay と ccache は名前付きの volume に置かれ、container を作り直しても残る。
- `runArgs` の `--network=host`・`--ipc=host`・`--privileged` などは、既定ではコメントにしてある（container の外と混線しないように）。
- 自動で入る拡張機能に `GitHub.copilot`（外部と通信する AI の機能）がある。
- `Dockerfile` の `builder` の段で `RTI_NC_LICENSE_ACCEPTED=yes` として、RTI Connext のライセンスへの同意を自動で済ませている。
- 今の環境には Docker が無い（VS Code は Windows の側にある）。

決めたこと（2026-11-28）: Docker は WSL の Ubuntu に Docker Engine を入れる手順にする（導入はユーザー）。ページは Local Installation の直後に置く。container の中で画面を出すことは説明だけにする。

| 節 | 中身 | 公式との違い |
| --- | --- | --- |
| 冒頭 | 製品の開発でチームの環境がばらつく、という物語調の導入。注記（出典・Jazzy が前提・確かめた範囲） | 足す |
| 0. 学習目標と完了条件 | VS Code で `navigation2` の `jazzy` を dev container で開き、中のターミナルで `colcon build` と `ros2` のコマンドが通る | 足す |
| 1. 全体像 | Windows の VS Code → WSL → Docker → container（`ros:jazzy` → `builder` → `dever`）、ソースの bind mount と 2 つの volume（インラインの SVG） | 足す |
| 2. dev container とは | 何か・なぜ使うか・どう動くか。Local Installation（WSL に直接入れる）との違い | 再構成 |
| 3. 準備 | WSL の Ubuntu に Docker Engine を入れる（Docker の公式の手順の要点。systemd の確かめ方）、`docker` グループの意味、VS Code の WSL と Dev Containers の拡張機能 | 足す（公式は前提として列挙するだけ） |
| 4. container で開く | `code .` → Reopen in Container。初回に起きること（image の作成、`onCreateCommand` での全体のビルド）と待ち時間、ログの見方 | 再構成 |
| 5. 中で使う | ターミナル、`/opt/overlay_ws`、一部のパッケージだけのビルド、`docker exec` で入る形と、そのとき VS Code のターミナルと環境の変数が違うこと（`devcontainer exec` は扱わないことにした） | 再構成 |
| 6. 寿命と作り直し | container は使い捨てで、volume とソースは残る。Rebuild と Without Cache。変更は `Dockerfile` と `devcontainer.json` に書く | 再構成 |
| 7. 画面と通信 | 既定の設定では画面を扱わないこと（確かめていない）。`visualizer` の段は Gazebo Classic が前提なので扱わない。`runArgs` の各項目の意味と、コメントにしてある理由 | 足す（Classic の部分は説明だけ） |
| 8. 安全のために | 信頼できるワークスペースだけ開く。自動で入る拡張機能（Copilot など）と、自動で同意しているライセンス（RTI Connext）を、開く前に確かめる | 公式の注意に、具体の確かめ所を足す |
| 9. 製品に組み込むなら | チームと CI で環境をそろえる。`docker build` と `nav2_docker` の image（Docker Installation の要点）を自社の配布に使う場合の考え方。ライセンスの確認 | 足す |
| 末尾 | 次のページ・出典・このページの用語 | — |

## Nav2 Behavior Trees の構成案

元にする公式のページ: Getting Started / Nav2 Behavior Trees（`jazzy`、`b22554c`）の 10 本の原稿（`index.md`、Nav2 に特有の節の紹介、既定の木の詳しい説明、7 つの木の例。合わせて約 1,150 行）。2 ページに分ける（2026-11-28 に決めた）。1 枚めは `05_nav2_behavior_trees.html`（Navigation Concepts と同じく、フォルダの名前を使う）で、`index.md`・Nav2 に特有の節・既定の木の詳しい説明と実習を扱う。2 枚めは `06_provided_behavior_trees.html`（木の原稿は 1 つのファイルではないので、公式の索引の見出し「Provided Nav2 Behavior Trees」から付けた）で、`trees/` の木の例を 1 つずつ説明する。木の XML は、原稿も `nav2_bt_navigator`・`nav2_behavior_tree` の `package.xml` も Apache-2.0。前提: Quickstart（シミュレーションの起動）と Navigation Concepts の 4 節（BT の基本）。主に当たる到達点: 2（behavior tree が何をしているかを説明できる）。

調べて分かったこと（根拠を添える）:
- 6 つの木の例（Navigate To Pose・Navigate Through Poses・Pause Near Goal-Obstacle・Consistent Replanning・Follow Dynamic Point・Odometry Calibration）と既定の木の詳しい説明の XML は、apt の `ros-jazzy-nav2-bt-navigator` 1.3.14 の `/opt/ros/jazzy/share/nav2_bt_navigator/behavior_trees/` の同名のファイルと、節と属性がすべて同じ（Python で XML を読んで比べた。違いは行の折り返しと見出しのコメントだけ）。
- Navigate on Route Graph with Recovery の木は、Jazzy では公式の形のまま使えない見込み。XML が apt にも `jazzy` のソースの先頭（`c7046550`）にも無く、使う節のうち `WouldARouteRecoveryHelp` が `/opt/ros/jazzy/share/nav2_behavior_tree/nav2_tree_nodes.xml` に無い（ほかの `ComputeRoute`・`ConcatenatePaths` などはある）。実際に読み込んで確かめてはいない。
- `index.md` の「とても簡単な navigator」の XML（`PipelineSequence`・`DistanceController`・`ComputePathToPose`・`FollowPath`）は、`BTCPP_format` の属性が無い。2026-11-28 に画面なしで確かめたところ、`The first tag of the XML (<root>) should contain the attribute [BTCPP_format="4"]` の知らせを出して読み込まれ、走った（QA 表の「Nav2 Behavior Trees の確認」の行。後ろ向きの目標では回復をせずに `ABORTED`）。
- 目標の型 `nav2_msgs/action/NavigateToPose` に `string behavior_tree` の欄がある（`/opt/ros/jazzy/share/nav2_msgs/action/NavigateToPose.action`）。目標ごとに木のファイルを指定できるので、設定のファイルを変えずに、自分で書いた木で走らせられる。
- 原稿の図（`assets/*.png`）は転載しない。既定の木は 30 節あり、図にするなら SVG の手描き（`svg-diagram`）の規模。

| 節 | 中身 | 公式との違い |
| --- | --- | --- |
| 冒頭 | 製品で「障害物が消えるまで待ちたい」「エレベーターを待ちたい」など、動きの手順を変えたくなる場面の物語調の導入。注記 | 足す |
| 0. 学習目標と完了条件 | 既定の木を読んで、どの順で何を試すかを説明できる。自分で書いた木の XML に切り替えて走らせ、既定の木との振る舞いの違い（回復の有無）をログで説明できる（2026-11-28 に改めた。簡単な木は、作成時の目標では失敗したため） | 足す |
| 1. 全体像 | BT の節の 4 種類（action・condition・decorator・control）と、Nav2 の木で節が action でサーバーを呼ぶこと。BT の node と ROS 2 の node・action の語の違い | 公式の warning を前に出す |
| 2. Nav2 に特有の節 | 主な action・condition・decorator と、`PipelineSequence`・`RecoveryNode`・`RoundRobin` の働き | 再構成。図は自作 |
| 3. いちばん簡単な木 | `index.md` の簡単な navigator。何が無いか（回復・再試行など） | 再構成 |
| 4. 実習: 自分の木で走らせる | Quickstart の起動 → 初期位置 → `ros2 action send_goal` で、既定の木と 3 節の木を `behavior_tree` の欄で指定して走らせ、ログの違いを見る | 足す |
| 5. 既定の木を読む | Navigate To Pose の木（詳しい説明の原稿）。航行の subtree と回復の subtree、再計画の周期、回復の順番 | 再構成 |
| 6. 次のページへ | 用意されている木の例は、次のページ（`06_provided_behavior_trees.html`）で 1 つずつ見る | — |
| 7. 製品に組み込むなら | 自社の木を作るときの考え方（既定の木から始める、木のファイルの版の管理、自作の節は plugin の章へ） | 足す |
| 末尾 | 次のページ・出典・このページの用語 | — |

2 枚め（`06_provided_behavior_trees.html`）の骨組み: 冒頭・学習目標 → 木の一覧の表（何をする木か・ファイル名・既定の木との違い。Navigate To Pose は 1 枚めの 5 節で読むので、表から 1 枚めへ送る） → 木ごとの節（Navigate Through Poses・Pause Near Goal-Obstacle・Consistent Replanning・Follow Dynamic Point・Odometry Calibration） → Route Graph の木は「Jazzy の版には入っていない」と理由を添えて一言だけ触れ、公式へリンクする → 製品に組み込むなら。実習を置くかと細部は、1 枚めを書いた後に詰める。

### 2 枚めの構成案（2026-11-28 に詰めた）

元にする原稿: `trees/` の 7 本（写しは `notes/sources/05_nav2_behavior_trees/trees_*.md`。XML の照合は `apt_1.3.14/`）。前提: 1 枚め（`05_nav2_behavior_trees.html`）。1 枚めで説明済みの節（`PipelineSequence`・`RecoveryNode`・`RoundRobin`・`GoalUpdated`・`WouldA…RecoveryHelp`・`…Selector`）は、説明を繰り返さず 1 枚めの節へ送る。

調べて分かったこと（根拠を添える）:
- Navigate Through Poses の原稿の本文は「経由点の `0.5` 以内に入ったら取り除く」と書くが、XML は `radius="0.7"`（原稿・apt 1.3.14 とも）。`0.5` は `RemovePassedGoals` の `radius` の既定値（`nav2_tree_nodes.xml`）。本文では XML の値を書き、既定値が 0.5 であることを添える。
- Navigate Through Poses の木は、`navigate_through_poses` の navigator の既定の木（`nav2_params.yaml` は `default_nav_through_poses_bt_xml` を指定せず、空なら `nav2_bt_navigator` の木を読む〈Configuration Guide の `configuring_bt_navigator.md`〉。読むファイル名は、apt の `/opt/ros/jazzy/lib/libnav2_navigate_through_poses.so` の中の文字列 `/behavior_trees/navigate_through_poses_w_replanning_and_recovery.xml` で確かめた）。目標の型 `NavigateThroughPoses` の feedback に `number_of_poses_remaining` があり、経由点を取り除いた結果を `--feedback` で見られる。
- Follow Dynamic Point の `GoalUpdater` が購読する topic は、設定 `goal_updater_topic`（既定 `goal_update`。Configuration Guide の `GoalUpdater.md` では、XML の属性とは別の Parameters の節に載る。どこに書くか〈bt_navigator の parameter か〉は確かめていない）。公式の Tutorials に、この木を使う実習（`navigation2_dynamic_point_following`）がある。木は取り消されるまで終わらず、回復の部分が無い。
- `PathLongerOnApproach` の既定は `prox_len` 3.0 m・`length_factor` 2.0（XML も同じ値）。目標の手前 3 m で、新しい経路が前の 2 倍より長くなったら、子（制御の取り消しと 5 秒の待ち）を走らせる。
- Odometry Calibration は、2 m の辺の正方形を左回りに 3 周する。Quickstart の世界（`tb3_sandbox`）の初期位置の付近には柱があり、2 m 四方の空きは無い見込み（確かめていない）。
- apt の `behavior_trees/` には、原稿で説明していない木が 6 本ある（`navigate_w_replanning_time.xml` など。`jazzy` のソースの `behavior_trees/` も同じ 12 本）。原稿に説明が無いので、ページでは一覧に名前を挙げるだけにする。

| 節 | 中身 | 公式との違い |
| --- | --- | --- |
| 冒頭 | 製品の要求（倉庫で棚を順に回る、人について行く、ゴールの前のフォークリフトが去るまで待つ）ごとに、木を選び替える、という物語調の導入。注記 | 足す |
| 0. 学習目標と完了条件 | 用意されている木から用途に合うものを選び、既定の木（Navigate To Pose）との違いを、どの節が違いを生むかで説明できる | 足す |
| 1. 木の一覧 | 表（木・ファイル名・何をする木か・既定の木との違い・使う action）。Navigate To Pose は 1 枚めへ送る。Route Graph の木は「Jazzy の版には入っていない」と理由を添えて一行。原稿で説明していない apt の木は名前だけ | 足す（公式は索引だけ） |
| 2. Navigate Through Poses | `goals` の並び、`RemovePassedGoals`（`radius` 0.7）、3 秒ごとの再計画、文脈ごとの回復。`…Selector` の節を外から切り替えるより木の中で分けるのがよい、という公式の考え | 再構成 |
| 3. 実習: 経由点を順に回る | Quickstart の起動 → 初期位置 → `ros2 action send_goal /navigate_through_poses … --feedback` で 2 つの経由点を送り、`number_of_poses_remaining` が減るのを見る（2026-11-28 に決めた。座標は確かめて選ぶ） | 足す |
| 4. Pause Near Goal-Obstacle | `MonitorAndFollowPath`（`ReactiveSequence`）、`PathLongerOnApproach` の条件、取り消して待つ流れ。障害物が去った場合と去らない場合の 2 つの結末（自作の SVG の模式図。公式の GIF と動画はリンク） | 再構成。図は自作 |
| 5. Consistent Replanning | 経路を計算し直す 3 つの条件（経路が無効・目標が更新された・10 秒たった）を、`Fallback` と `Inverter` の組み合わせで読む | 再構成 |
| 6. Follow Dynamic Point | `GoalUpdater` と `/goal_update`、`TruncatePath`（1.0 m 手前で止まる）、`KeepRunningUntilFailure`、回復が無く取り消すまで終わらないこと。実習は Tutorials の章へ送る | 再構成 |
| 7. Odometry Calibration | `DriveOnHeading` と `Spin` で正方形を 3 周する。目標を使わない木であること、広い場所が要ること | 再構成 |
| 8. 製品に組み込むなら | 木を選ぶ・組み合わせる考え方、`default_nav_through_poses_bt_xml` などで既定の木を差し替える、自作の節は plugin の章へ | 足す |
| 末尾 | 次のページ・出典・このページの用語 | — |

書いたときに変えた点（2026-11-28）: 1 節の表の最後の列は「使う action」ではなく「このページ」（どの節で読むか）にした（使う action は 2 節で書くので）。4 節の図は、2 つの結末ではなく、見張りの枝の構造の図にした（結末は 2 つの箇条書きで足り、違いを生む節の形を見せるほうが学習目標の 2 に合うため）。8 節の「自作の節は plugin の章へ」は、1 枚めの 6 節で書いたので繰り返さなかった。

## First-Time Robot Setup Guide の構成案

区切りの全体: 原稿は `docs/configuration_and_development/first_time_robot_setup_guide/`（`jazzy`、`b22554c`、2026-08-31）。原稿が導入を求めるパッケージ（`xacro`・`joint_state_publisher_gui`・`robot_localization`・`ros_gz`・`sdformat_urdf`・`slam_toolbox`）は、作成時の PC に入っている（2026-11-28、`dpkg -l` で確かめた）。読者向けの導入のコマンドは、各ページの初めて使う節に置く。

### 7 枚め: Setting Up Transformations（2026-11-28 に作った）

元にする原稿: `transformation/setup_transforms.md`（116 行）と、案内の `index.md`（47 行）・`gazebo/index.md`（76 行）。前提: Navigation Concepts の 6 節（REP 105 の木、`map`→`odom`→`base_link`→センサー、`tf2_echo`）。主に当たる到達点: 5。

調べて分かったこと:
- 4 のページの 6 節が、REP 105 の木と、誰がどのつながりを配るかと、Nav2 を起動した状態での `tf2_echo` を、すでに扱っている。7 では繰り返さず、そちらへ送る。7 で足すのは、親と子の向き（逆向きは符号が反対）、`static_transform_publisher` の実習、REP 103。
- 原稿の実習は、Nav2 もシミュレーションも使わない（`static_transform_publisher` と `tf2_echo` だけ）。`tf2_ros` と `tf2_tools`（0.36.23）は入っている。

| 節 | 中身 | 公式との違い |
| --- | --- | --- |
| 冒頭 | 自分のロボットを Nav2 に載せるには、Nav2 にロボットの形・動き・見えるものを教える必要がある、という物語調の導入。この区切り（7〜15）で `sam_bot` を一から組み立てること。注記 | 再構成（案内の 2 ページ） |
| 0. 学習目標と完了条件 | 2 つの座標系の関係を、親・子・移動量で書ける。`static_transform_publisher` で配り、`tf2_echo` で両向きを確かめられる。Nav2 が求める 3 つのつながりのうち、自分で用意するのがどれかを言える | 足す |
| 1. この区切りで作るもの | 7〜15 の流れの表（何を足すと、Nav2 に何が届くか）。`sam_bot` と、原稿のコードの在りか（`navigation2_tutorials` の `sam_bot_description`） | 再構成 |
| 2. 座標系の木 | `base_link` と `base_laser` の例。親から子への移動量 (0.1, 0, 0.2)、逆向きは符号が反対。木なので、2 つの座標系をつなぐ道は 1 つ。自作の SVG（横から見たロボットと 2 つの座標系、木） | 再構成。図は自作 |
| 3. 実習: 固定の変換を配る | T1 で `static_transform_publisher`、T2 で `tf2_echo` を両向きに。`/tf_static` を 1 回だけ見て、固定の変換がどの topic で配られるかを見る | 再構成（逆向きと `/tf_static` を足す） |
| 4. 座標系の決まり | REP 103（右手系・X が前・Z が上・SI 単位）。REP 105 は 4 のページの 6 節へ送り、Nav2 が求める 3 つのつながりと、`base_laser` は REP 105 に無い名前であること、センサーごとに `base_link` へのつながりが要ることを書く | 再構成 |
| 5. 製品に組み込むなら | 実機では `static_transform_publisher` ではなく URDF と `robot_state_publisher`（次のページ）。取り付け位置の測り誤りが、障害物の位置の誤りになる | 足す |
| 末尾 | 次のページ・出典・このページの用語 | — |

書いたときに変えた点（2026-11-28）: 0 節の学習目標 3 は「自分で用意するのがどれか」ではなく「それぞれを誰が配るのか」にした（1 回めのレビューで、odometry をロボットの側の仕事から外して読める、と指摘されたため。QA 表の 07 の 1 回めの「レビュー」の行）。1 節の表は「何を足すと Nav2 に何が届くか」ではなく「すること」の列にした（8 以降の中身を確かめる前に、Nav2 に届くものまで書くと誤りうるため）。4 節では、REP 105 を 4 のページへ送るだけにせず、3 つの座標系の意味を 1 文ずつ書いた（3 つのつながりの説明を、その場で読めるようにするため）。3 節に、回転を入れた逆向きの実習（3-5 節）を足した（学習目標 1 の「回転」に対応する実習が無く、回転があると逆向きが符号の反転だけでは済まないことを確かめられなかったため。QA 表の精査の後の「レビュー」の行）。5 節に「1 つのつながりを配るのは 1 つだけにする」を足した。

### 8 枚め: Setting Up The URDF（2026-11-29 に作った）

元にする原稿: `urdf/setup_urdf.md`（476 行。`b22554c`）。照合に使うもの: `ros-navigation/navigation2_tutorials` の `jazzy`（`f3bd892`）の `sam_bot_description`（区切りの全部を終えた後の最終形）、`ros/robot_state_publisher` の `jazzy`（`d1b994d`、3.3.4。apt の版と同じ）、`ros/kdl_parser` の `jazzy`（`c6f0299`、2.11.0。apt の版と同じ）、入っている `joint_state_publisher` 2.4.3 のソース。写しは `notes/sources/08_setup_urdf/`。前提: 7 のページ（座標系の木・親と子・`/tf_static`・`tf2_echo`）。主に当たる到達点: 5。

調べて分かったこと:
- `robot_state_publisher` は、URDF の joint のうち固定（`fixed`）のものを `/tf_static` に配り、それ以外は `joint_states` を受けてから `/tf` に配る（`robot_state_publisher.cpp` の `addChildren`・`publishFixedTransforms`・`publishTransforms`。FLOATING は配らない）。読み込んだ URDF を `robot_description` の topic に transient local で出す（同 132〜135 行・213 行）。回る joint（`continuous`）の車輪は、`joint_states` が来ないと tf が出ない（`robot_state_publisher.cpp` の 300〜362 行。`/tf` に配る処理は `joint_states` を受けたときだけ呼ばれる。QA 表の「08 の確認」の補記の行）。`joint_states` の時刻が「前に配った時刻＋配る間隔」より古いものは捨てる（同 334〜340 行。時刻が 0 の `ros2 topic pub` では tf が出なかった）。
- `joint_state_publisher` は、固定でない joint の値を `joint_states` に出す。URDF は `robot_description` の topic から受け取る（`joint_state_publisher.py` の 402〜409 行・425 行）。
- 根の link に慣性があると、`kdl_parser` は警告を出すだけで、止まらない（`kdl_parser.cpp` の 186〜193 行）。原稿が慣性を `base_footprint` に置くのはこの警告を避けるため。
- 原稿の `package.xml` の `<exec_depend>rviz</exec_depend>` は、ROS 2 の名前では `rviz2`（最終形の `package.xml` の 16 行）。`colcon build` は通るが、rosdep で依存を入れるときに解決できない（`rosdep resolve rviz` は「no rosdep rule」。2026-11-29 に確かめた）。
- 最終形の `display.launch.py` は、`robot_state_publisher` に URDF ではなく SDF を渡し（17・25 行）、`joint_state_publisher` を使わない。次の 9 のページで、シミュレーター用の SDF を作り、`sdformat_urdf` で SDF を robot description として読ませる形に移る（`setup_sdf.md` の 13・27 行）。8 で作る URDF は、9 で SDF に置き換わる。
- Nav2 の costmap が footprint の中心にする座標系は `robot_base_frame`（既定は `base_link`。`costmap_2d_ros.cpp` の 127 行。1.3.14 との差は、この行には無い）。最終形の設定も `base_link`。原稿の「Nav2 は円の footprint の中心を `base_footprint` で決める」は、ソースと食い違う。AMCL の `base_frame_id` は最終形の設定で `base_footprint`。
- 原稿の「詳しくは」のリンク（`wiki.ros.org` の URDF・`robot_state_publisher`・`joint_state_publisher`）は ROS 1 の文書。

| 節 | 中身 | 公式との違い |
| --- | --- | --- |
| 冒頭 | 7 では変換を 1 本ずつ手で配ったが、センサーが増えると手で配るのは続かない、という物語調の導入。注記（出典・Jazzy が前提・確かめた範囲） | 再構成 |
| 0. 学習目標と完了条件 | URDF の link と joint で、ロボットの形と座標系の木を書ける。`robot_state_publisher` が固定の joint と回る joint をどこに配るかを言える。RViz2 で `sam_bot` を見られる | 足す |
| 1. URDF と robot_state_publisher | URDF（link・joint・xacro）と `robot_state_publisher` の役割。URDF と SDF の関係（8 で URDF、9 で SDF に移ること） | 再構成（原稿の冒頭の注記と最初の節。9 への移り方を足す） |
| 2. 準備 | `xacro`・`joint_state_publisher_gui` の導入。workspace `~/sam_bot_ws` を作り、`src` の下で `ros2 pkg create` | 再構成（原稿は作る場所を書いていないので、workspace を明示する） |
| 3. URDF を書く | 定数（xacro の property）→ `base_link` → `base_footprint` と固定の joint → 車輪の macro と回る joint → キャスター。自作の SVG（横と上から見た `sam_bot` と、各 link の原点と寸法。地面の高さで寸法が合うこと） | 再構成。図は自作（公式の画像は使わない） |
| 4. ビルドして起動する | `package.xml`（`rviz2` に直す）・`display.launch.py`・`config.rviz`・`CMakeLists.txt`。workspace の直下で `colcon build` | `rviz` を `rviz2` に直す。ビルドの場所を明示する |
| 5. 確かめる | (1) RViz2 で見る（模式図。写真は後から）。(2) `/tf_static` と `/tf` に何が出るか、`tf2_echo` で車輪の位置。(3) GUI のスライダーで車輪を回す | 足す（(2) は画面なしで確かめられる形にする） |
| 6. 物理の性質を足す | 慣性の macro、`collision`、根の link に慣性を置かない理由（`kdl_parser` の警告）。RViz2 の `Collision Enabled`。9 で SDF に移ることを再び書く | 再構成 |
| 7. 製品に組み込むなら | URDF はセンサーの取り付け位置の正本になる（7 の 5 節の続き）。`base_footprint` と `base_link` の使い分け（Nav2 の `robot_base_frame` の既定は `base_link`）。CAD から寸法を起こすこと | 足す |
| 末尾 | 次のページ・出典・このページの用語 | — |

書いたときに変えた点（2026-11-29）: 2 節に `sudo apt upgrade` を足した。`package.xml` と `CMakeLists.txt` は、足す行ではなくファイルの全体を示した。5 節の (2)・(3) は、5-2 節（tf を見る）と 5-3 節（車輪を回す）に分け、RViz2 を見る (1) を 5-1 節にした。6 節に図 2（Displays の欄の模式図）を置いた。1 節の「製品の実機では URDF を使うことが多い」は、原稿の位置づけの言い方に弱めた（QA 表の「08 のレビュー」の行）。

確かめ方（案）: `notes/outputs/08_setup_urdf/sam_bot_ws` に原稿どおりのパッケージを作って `colcon build` し、`xacro` で展開して `check_urdf` に通す（ここまでは node を起動しない）。node の起動は承認を得てから、`robot_state_publisher` と `joint_state_publisher`（GUI の無いもの）を別々に起動し、`/tf_static`・`/tf`・`/joint_states`・`/robot_description` と `tf2_echo` を見る。RViz2 と GUI のスライダーはユーザーが画面で確かめる（確認待ちの一覧に足す）。

### 9 枚め: Setting Up The SDF（2026-12-03 に作った）

元にする原稿: `sdf/setup_sdf.md`（250 行。`b22554c`）。照合に使うもの: `navigation2_tutorials` の `jazzy`（`f3bd892`）の最終形の SDF と `display.launch.py`、`ros/sdformat_urdf` の `jazzy`（`36378d2`。apt の版 1.0.2 との差は README と CMake の 1 行だけ）、`ros2/urdf` の `jazzy`（`2c6f1d0`。apt の版 2.10.1 のタグと同じ）、入っている `joint_state_publisher`・`joint_state_publisher_gui` 2.4.3 のソース、`libsdformat14` 14.9.0。前提: 8 のページ（URDF・`display.launch.py`・`robot_state_publisher` の配り分け・根の link の慣性の警告）。主に当たる到達点: 5。

調べて分かったこと:
- 原稿の 09 は Gazebo を起動しない。SDF を書き、`sdformat_urdf` を通して `robot_state_publisher` に読ませ、RViz2 で見るまで（`setup_sdf.md` の 224〜246 行）。Gazebo の起動は 10（Odometry）から（最終形の `display.launch.py` の 34〜71 行・84 行）。前の申し送りの「Gazebo を画面なしで起動する」は誤りで、要る起動は 8 と同じ node だけ。
- `urdf` は、入っている plugin の `might_handle` の値がいちばん小さいものを選ぶ（`ros2/urdf` の `urdf/src/model.cpp` の 137〜173 行）。`sdformat_urdf` は、根の要素が `sdf` の記述を引き受ける（`sdformat_urdf_plugin.cpp` の 52〜69 行）。このため `robot_state_publisher` の中身を変えずに SDF を渡せる。
- 変換の制約: world を含む SDF・`<model>` の `pose` は断る。canonical link を URDF の根にする（`sdformat_urdf.cpp` の 71〜100 行・145〜161 行）。SDF の `revolute` は URDF の `revolute` のまま、範囲（`-inf`〜`inf`）も写す（同 488〜489 行・555〜560 行）。
- `kdl_parser` の根の link の慣性の警告は、`sdformat_urdf` がどの link にも `inertial` の欄を作り（`sdformat_urdf.cpp` の 337〜347 行）、`kdl_parser` が欄の有無だけを見る（`kdl_parser.cpp` の 186〜193 行）ために、SDF では必ず出る。原稿の「変換の癖」は正しい（2026-12-03 の 1 回めのレビューの高 2 で訂正した。初めは「既定の 1 kg が入るため」と誤って書いていた）。それとは別に、慣性を書かない `base_link` には SDF の既定（質量 1 kg、慣性の対角 1）が入る（控えは `notes/outputs/09_setup_sdf/sdf_inertial.txt`）。この 1 kg は 10 以降の Gazebo の物理にも入る（推測。10 で確かめる）。
- `joint_state_publisher` は根の要素が `sdf` の記述を自分で読み、`revolute` の範囲を数として読む（`joint_state_publisher.py` の 70〜130 行・278〜286 行）。範囲が `-inf`〜`inf` なので、GUI のスライダーの換算（`joint_state_publisher_gui.py` の 255〜256 行）が NaN を整数にしようとして、初期化の `centerEvent`（同 207 行・242〜246 行）で `ValueError` になるはず（式だけを Python で試した。控えは `gui_nan.txt`。node を起動して確かめる）。8 の `display.launch.py` の既定は `gui:=True` なので、原稿のとおりに起動すると、ここで読者が止まりうる。
- 原稿の SDF は `gz sdf -k` で「Valid.」。ビルドも通る（控えは `notes/outputs/09_setup_sdf/build.log`）。

| 節 | 中身 | 公式との違い |
| --- | --- | --- |
| 冒頭 | 8 の URDF は RViz2 では見られるが、この後の章でシミュレーターにセンサーや駆動の仕組みを足すには、シミュレーターの言葉（SDF）で書く必要がある、という物語調の導入。注記（出典・Jazzy が前提・確かめた範囲） | 再構成 |
| 0. 学習目標と完了条件 | SDF の model・link・joint・`pose relative_to` を読み、8 の URDF との対応を言える。`sdformat_urdf` で SDF を `robot_state_publisher` に読ませ、8 と同じ座標系の木が出ることを確かめられる | 足す |
| 1. SDF と sdformat_urdf | SDF とは（world・model・plugin）。なぜ移るか（以後の章でセンサーと plugin を SDF に足し、最終形は SDF 1 本）。`sdformat_urdf` の仕組み（`urdf` の plugin として、`sdf` で始まる記述を URDF の構造に変える）と制約（world・model の pose・canonical link が根） | 再構成（仕組みと制約を足す） |
| 2. 準備 | `sdformat_urdf` の導入 | 再構成 |
| 3. SDF を書く | 8 の URDF との対応の表（`robot`→`model`、`origin`→`pose relative_to`、`continuous`→`revolute` と無限の範囲、色、慣性の macro の `pose`）。部分ごとに説明し、最後にファイル全体 | 再構成（対応の表を足す） |
| 4. ビルドして起動する | `default_model_path` を SDF に変える。`colcon build --symlink-install` | 再構成 |
| 5. 確かめる | (1) RViz2 で見る（8 と同じ見え方。GUI の扱いは確かめの結果で決める）。(2) `tf2_echo` で 8 と同じ位置か。(3) 根の link の慣性の警告と、その理由（`sdformat_urdf` がどの link にも `inertial` の欄を作るため。初めは「既定の 1 kg」と誤って書いていた。2026-12-03 に訂正） | 足す（(2)・(3)・GUI の扱い） |
| 6. 製品に組み込むなら | 記述を 1 本にする（URDF と SDF の二重管理を避ける）。書かなかった値に既定が入ること（慣性）。`sdformat_urdf` の制約 | 足す |
| 末尾 | 次のページ・出典・このページの用語 | — |

確かめた結果（2026-12-03。QA 表の「09 の確認」の行）: 原稿の SDF のまま 8 の launch で起動すると、GUI のスライダーの node は初期化で `ValueError` の Traceback を出すが、落ちずに角度 0 を出し続け、車輪の tf は 8 と同じ値で出た。決めたこと: ページの SDF では、車輪の joint を `continuous` にして `<limit>` を外す（原稿・最終形との違いとして書く）。10 以降の Gazebo で問題になったら見直す。変えた SDF では例外が出ず、tf も同じだった。

書いたときに変えた点（2026-12-03）: 1 節の制約は、エラーになるもの（world・model の pose・木にならないつながり）と、joint の種類（README はエラーとするが、ソースでは floating に置き換える）に分けた。5-1 節の警告の理由は、既定の 1 kg ではなく、`sdformat_urdf` がどの link にも `inertial` の欄を作るためと書いた。3-7 節に、要素の名前の誤りは `gz sdf -k` で Warning だけで `Valid.` になることを足した。6 節は 4 項目（記述を 1 つにする・既定の値・`sdformat_urdf` の制約・組み合わせたら起動して確かめる）にした。`colcon build --symlink-install` は 8 と同じ `colcon build` にした（QA 表の「09 のレビュー」の行）。

確かめ方（済み。結果は QA 表の「09 の確認」の行）: node を起動しない分（ビルド・`xacro`・`gz sdf -k`・既定の慣性）は済んだ（`notes/outputs/09_setup_sdf/run_build.sh`）。node の起動は承認を得てから `tools/sim/bg.sh` で、`robot_state_publisher` に SDF を渡して警告と `/tf_static`・`/robot_description` を見る。`joint_state_publisher`（GUI 無し）で `/joint_states` と車輪の tf を見る。`joint_state_publisher_gui` を画面無し（`QT_QPA_PLATFORM=offscreen`）で起動し、`ValueError` で止まるかと `/joint_states` を出すかを見る。RViz2 はユーザーが画面で確かめる（確認待ちの一覧に足す）。

### 10 枚め: Setting Up Odometry - Gazebo（2026-12-15〜16 に作った）

元にする原稿: `odom/setup_odom_gz.md`（582 行。`b22554c`）。照合に使うもの: `navigation2_tutorials` の `jazzy`（`f3bd892`）の最終形（SDF・`display.launch.py`・`bridge_config.yaml`・`my_world.sdf`・`CMakeLists.txt`・`package.xml`）、`gazebosim/ros_gz` の `1.0.25`（`b87d752`。apt の版と同じ）、`gazebosim/gz-sim` の `gz-sim8_8.15.0`（`446a443`。apt の vendor の中身の版と同じ）、入っている `teleop_twist_keyboard` 2.4.1、`~/nav2_ws/src/navigation2`（`jazzy`）の `nav2_util`。写しは `notes/sources/10_setup_odom_gz/`。前提: 9 のページ（SDF・`sdformat_urdf`・`display.launch.py`・車輪の joint を `continuous` にしたこと）、4 のページの 6 節（`odom` と `map`）、環境構築の 8 節（`ros-jazzy-ros-gz` は導入済み）。主に当たる到達点: 5。

調べて分かったこと:
- 原稿の流れ: odometryの説明 → 実機での作り方（車輪の式・`ros2_control` の `diff_drive_controller`。実習なし）→ Gazebo の plugin（IMU・DiffDrive・JointStatePublisher）を SDF に足す → ブリッジの設定 → world → launch を書き換える（`joint_state_publisher` を外し、`GzServer`・`RosGzBridge`・spawn・`gz sim -g` を足す）→ 起動して `ros2 topic list` と teleop で確かめる。Gazebo を起動するのはこの章から。
- 原稿の部品は入っている版にすべてある: `ros_gz_sim.actions.GzServer`・`ros_gz_bridge.actions.RosGzBridge`・`gz_spawn_model.launch.py`（引数 `world`・`topic`・`entity_name`・`z`）、gz-sim の `diff-drive`・`joint-state-publisher`・`imu`・`sensors`・`physics` の plugin。ブリッジの型の組み合わせ（`TwistStamped`↔`gz.msgs.Twist`、`JointState`↔`gz.msgs.Model`、`TFMessage`↔`gz.msgs.Pose_V` など）も対応表にある（`rosgz_mappings.py` の 44・97・117 行）。
- `GzServer` が起動するサーバーは、一時停止せずに走り始める（`rosgz_gzserver.cpp` の 89 行 `Run(true, 0, false /*paused*/)`）。`gz sim -g` は画面だけ。
- DiffDrive は、車輪の joint の角度からodometryを計算し（`gzsim_DiffDrive.cc` の 510〜537 行の `UpdateOdometry`。シミュレーターの真の位置は使わない）、`odom_topic` に `Odometry`、`tf_topic` に同じ位置を `Pose_V` で配る（同 548〜601 行）。速度は前後の `linear.x` と回転の `angular.z` だけを入れる（同 556〜557 行）。配る間隔の既定は 50 Hz（同 323 行）。`topic`・`odom_topic`・`tf_topic` を書かないと `/model/<名前>/…` になる（同 336〜377 行）。
- 原稿の `wheel_separation` は 0.4 だが、SDF の車輪の中心の間隔は 2×(`base_width`/2＋`wheel_ygap`)＝0.36（9 のページの SDF の車輪の joint の `pose`）。原稿の本文は「`wheel_ygap` から決めた」と言うが、値は合っていない（最終形も 0.4。`final_sam_bot_description.sdf` の 281 行）。DiffDrive は同じ 0.4 で指令を車輪の速さに直し（`gzsim_DiffDrive.cc` の 630〜633 行）、odometryも 0.4 で計算するので、その場で回ると、実際の回転とodometryの向きがずれるはず（推測。起動して、Gazebo の真の位置と比べて確かめる）。
- JointStatePublisher は、`joint_name` を書かないと model の joint をすべて配る（`gzsim_JointStatePublisher.cc` の 89〜97 行）。固定の joint も入るはず（推測。起動して確かめる）。
- IMU: 原稿の本文は「REP 145 に合わせて `initialOrientationAsReference` を `false` にする」と言うが、原稿の SDF にその要素は無い（Gazebo Classic の plugin の名前）。gz-sim の Imu は、`<orientation_reference_frame>` が無いと、向きを初めの向きからの相対で出す（`gzsim_Imu.cc` の 225〜247 行のコメント。gz-sensors の中は読んでいない）。原稿のノイズのリンクは Gazebo Classic の文書。
- `gz_frame_id` は SDF の仕様に無い要素で、`gz sdf -k` は Warning を出すが `Valid.`（控えは `notes/outputs/10_setup_odom_gz/gz_check.txt`）。読むのは gz-sim の外（gz-sensors と推測）。起動して `/demo/imu` の `frame_id` で確かめる。
- `teleop_twist_keyboard` 2.4.1 は `stamped` の parameter を持ち、既定は `false`（入っている `teleop_twist_keyboard.py` の 143 行）。Nav2 の `enable_stamped_cmd_vel` は、Jazzy の既定が `false`（`nav2_util/twist_publisher.hpp` の 62〜65 行。1.3.14 との差は無い）。原稿のブリッジは `/demo/cmd_vel` を `TwistStamped` で受けるので、15 で Nav2 をつなぐときに合わせる必要がある（15 で確かめる）。
- Nav2 の `bt_navigator`・`velocity_smoother` などは、odometryを `odom` の topic から読む（`odom_topic` の既定。`bt_navigator.cpp` の 51 行など）。原稿の `/demo/odom` とは名前が違う（11 以降でどうつなぐかは、そのページで確かめる）。
- 原稿の world と `CMakeLists.txt` のリンクは `rolling`・`master` のブランチを指す。このページでは `jazzy` の最終形へリンクする。原稿の `CMakeLists.txt` の手順は「`world` を足す」と言うが、示す行には `config` も入っている（ブリッジの設定のため。両方要る）。
- world（`my_world.sdf`）は、Sensors の plugin に `ogre2` を指定している。この章の IMU は描画の要らないセンサーなので、画面なしでも動くはず（推測。起動して確かめる）。
- 原稿どおりに作った workspace は、ビルド・`xacro`・`gz sdf -k`（ロボットと world のどちらも `Valid.`）を通った（`notes/outputs/10_setup_odom_gz/run_build.sh`。node は起動していない）。

| 節 | 中身 | 公式との違い |
| --- | --- | --- |
| 冒頭 | 9 で SDF にした `sam_bot` を、この章で初めて Gazebo に置き、車輪を回して自分の位置を数えさせる、という物語調の導入。注記（出典・Jazzy が前提・確かめた範囲。Gazebo と RViz2 の画面は想定） | 再構成 |
| 0. 学習目標と完了条件 | Nav2 がodometryに求める 2 つ（`odom`→`base_link` の tf と `nav_msgs/Odometry`）を言える。Gazebo の plugin が配るものが、ブリッジを通って ROS 2 の topic になる流れを言える。`sam_bot` を Gazebo で動かし、`/demo/odom` と tf を確かめられる | 足す |
| 1. odometry とは | 局所的に連続だがずれていく。IMU は時間で、車輪は距離でずれる。`odom` と `map` の役割（4 の 6 節へ送る）。`nav_msgs/Odometry` の中身（位置は `header.frame_id`、速度は `child_frame_id` の座標系） | 再構成 |
| 2. 実機ではどう作るか | 差動二輪の式。`ros2_control` の `diff_drive_controller`（リンクだけ。実習なし）。原稿の ROS 1 の wiki へのリンクは載せない | 再構成（ROS 1 のリンクを外す） |
| 3. Gazebo の plugin を SDF に足す | 全体の図（Gazebo の plugin → Gazebo の topic → ブリッジ → ROS 2 の topic → `robot_state_publisher`・RViz2。自作の SVG）。IMU の link と sensor、DiffDrive（車輪の角度から数えること・`wheel_separation`）、JointStatePublisher、キャスターの摩擦 | 再構成（図・DiffDrive の数え方を足す。`initialOrientationAsReference` の扱いを直す） |
| 4. ブリッジの設定 | `bridge_config.yaml` の 1 項目の読み方（名前・型の組・向き）。`/clock` を渡す理由（`use_sim_time`） | 再構成 |
| 5. world と launch | world（`jazzy` へリンク）、`CMakeLists.txt`（`config` と `world`）、`package.xml`、launch の全体（同じ SDF の文字列が `robot_state_publisher` と spawn の両方に渡ること、container にまとめること、`gz sim -g` は画面だけ） | 再構成（仕組みを足す。リンクを `jazzy` に） |
| 6. 起動して確かめる | ビルド、起動、`ros2 topic list`、`/demo/odom` と tf、teleop（`stamped:=true`）で動かす。期待する結果は画面なしで確かめた控えから | 再構成（期待する結果を足す） |
| 7. 製品に組み込むなら | 実機は `ros2_control` などで `odom`→`base_link` と `Odometry` を出す。車輪の間隔と半径の誤りがodometryの誤りになる（`wheel_separation` の例）。共分散。`cmd_vel` の型（`TwistStamped`）を Nav2 の設定と合わせる | 足す |
| 末尾 | 次のページ・出典・このページの用語 | — |

確かめ方（案）: node を起動しない分は済んだ（上）。起動は承認を得てから `tools/sim/bg.sh` で、原稿の launch から画面の 2 つ（`gz sim -g` と RViz2）だけを外した写しを起動し、`ros2 topic list`、`/demo/imu`・`/demo/odom`・`/joint_states`・`/tf`・`/clock` の中身、`/demo/cmd_vel` に `TwistStamped` を送ったときのodometryと Gazebo の真の位置を見る。Gazebo と RViz2 の画面、teleop のキー操作は、ユーザーが確かめる（確認待ちの一覧に足す）。

## Quickstart の構成案

元にする公式のページ: Getting Started / Quickstart（`jazzy`、コミット `b22554c`）。前提: 環境構築のページ。

| 節 | 中身 | 公式との違い |
| --- | --- | --- |
| 冒頭 | 製品に Nav2 を組み込もうとする開発者が、まず「何が動くのか」を見る、という物語調の導入。注記（出典・期待する結果の出どころ・Jazzy が前提） | 足す |
| 0. 学習目標と完了条件 | シミュレーションの TurtleBot 3 を、RViz で指定した目標まで動かせる | 足す |
| 1. 全体像 | Gazebo・ROS 2・Nav2・RViz の関係（インラインの SVG） | 足す |
| 2. Nav2 を入れる | apt で入れる。`apt upgrade` で版をそろえることと、版の確かめ方 | 版の注意を足す |
| 3. 起動する | `source`・`ros2 launch`・`headless` の意味をその場で説明する。起動されるもの（AMCL・Nav2・RViz など）。移動の側は初期位置を待ち、待ちすぎると起動が打ち切られること（エラーの表示とやり直し方） | 用語の説明と打ち切りの説明を足す |
| 4. 初期位置を与える | 2D Pose Estimate。なぜ初期位置が要るのか（AMCL の推定の出発点） | 理由を足す |
| 5. 目標を与えて動かす | Nav2 Goal。BT navigator が action で目標を受け取る | ほぼ同じ |
| 6. 何が動いていたか | `ros2 node list`・`ros2 topic list` で、起動したものを確かめる。topic が抜けたときの集め直し方。`ros2 topic echo /cmd_vel --once` で速度の指令を読み、指令の段（`/cmd_vel_nav` → `/cmd_vel_smoothed` → `/cmd_vel`）を説明する | 足す |
| 7. 止め方 | 止め方と、止めるときに出るエラーの表示、残りのプロセスの確かめ方。困ったときの節は、実際に困ったことが出てから作る | 止めるときの表示を足す |
| 8. 製品に組み込むなら | Gazebo のロボット → 実機のドライバ、用意された地図 → 自分の環境の地図、RViz で手で与えた初期位置と目標 → 製品のアプリから与える | 足す |
| 末尾 | 次のページ・出典・このページの用語 | — |

RViz の操作（4 節・5 節）は、ユーザーが撮影した写真を後から差し込む。それまでは文章と SVG の模式図で説明する。

### 確かめた事実（ソースを読んで確認）

画面なしで起動して確かめた結果は、QA 表（2026-11-21 の「Quickstart の画面なしの確認」の行）と `docs/verification_notes.md` にある。

出どころ: `ros-navigation/navigation2` のタグ `1.3.14`（コミット `58e4019`）の `nav2_bringup/launch/`、`ros-navigation/nav2_minimal_turtlebot_simulation` のタグ `1.0.1`（コミット `6b64127`。Apache 2.0）の `nav2_minimal_tb3_sim/`。どちらも手元に入っている版と同じ番号。

- `tb3_simulation_launch.py` の主な引数と既定値: `headless`=True（True なら Gazebo はサーバー〈`gz sim -s`〉だけで、画面〈`-g`〉は False のときだけ起動）、`use_rviz`=True、`autostart`=true（RViz の Startup を押さなくても動き出す）、`use_composition`=True（Nav2 の node を 1 つの container `component_container_isolated` にまとめる）、`slam`=False、`map`=`nav2_bringup/maps/tb3_sandbox.yaml`、`params_file`=`nav2_bringup/params/nav2_params.yaml`、`world`=`tb3_sandbox.sdf.xacro`、`robot_name`=`turtlebot3_waffle`、初期の置き場所 (x, y)=(-2.00, -0.50)。
- 起動されるもの: Gazebo（サーバーと、`headless:=False` なら画面）、ロボットの出現（`ros_gz_sim` の `create`）、Gazebo と ROS 2 の橋渡し（`ros_gz_bridge` の `parameter_bridge`）、`robot_state_publisher`、RViz（`rviz_launch.py`）、Nav2 の本体（`bringup_launch.py`）。
- Nav2 の本体の node: 位置の推定（`localization_launch.py`）が `map_server`・`amcl`・`lifecycle_manager_localization`。移動（`navigation_launch.py`）が `controller_server`・`smoother_server`・`planner_server`・`route_server`・`behavior_server`・`velocity_smoother`・`collision_monitor`・`bt_navigator`・`waypoint_follower`・`docking_server`・`lifecycle_manager_navigation`。
- 橋渡しの topic（Gazebo → ROS 2）: `/clock`（`rosgraph_msgs/msg/Clock`）・`joint_states`・`odom`（`nav_msgs/msg/Odometry`）・`tf`・`imu`・`scan`（`sensor_msgs/msg/LaserScan`）。（ROS 2 → Gazebo）: `cmd_vel`（`geometry_msgs/msg/Twist`）。

## Local Installation の構成案

元にする公式のページ: Getting Started / Build and Install / Local Installation（`jazzy`、コミット `b22554c`。写しは `notes/sources/index/local_installation.md`）。到達点 1（あわせて 4 のプラグインの章で使う workspace と `colcon` の下地）。前提: 環境構築・Quickstart のページ。

方針（2026-11-22 のユーザーの決定）: ソースからのビルドを主にしつつ、環境構築と Quickstart で入れ済みの部分も、導入の手順の意味となぜ要るのかを解説する。環境構築のページはコマンドを入れて道具を導入する場、このページはその意味を知る場。公式の原稿から飛躍した説明はしない。

| 節 | 中身 | 公式との違い |
| --- | --- | --- |
| 冒頭 | 注記（出典・期待する結果の出どころ・Jazzy が前提）。これまでの章で入れたものの意味を知り、Nav2 をソースからも入れる、という導入 | 足す |
| 0. 学習目標と完了条件 | 2 つの入れ方（バイナリとソース）の違いを説明できる。ソースからビルドした Nav2 を `source` して使える | 足す |
| 1. 全体像 | 公式の 2 つの節（Dependencies・Nav2 Project）と、それぞれの 2 つの入れ方の対応表。このサイトでどこまで済んでいるか | 足す |
| 2. 依存するもの | ROS 2 本体と `colcon`・`rosdep`・`vcstool` が何のために要るか（環境構築の 5 節で入れたもの）。`vcstool` は公式が依存に挙げるが、この手順では使わない（`git clone` で取る）。ROS 2 をソースから入れる方法は、公式へのリンクだけ | 意味の説明を足す |
| 3. バイナリで入れる | Quickstart の 2 節の `apt install` の意味（`navigation2`・`nav2-bringup`・`nav2-minimal-tb*` が何か。`$ROS_DISTRO`）。入っているものを確かめる | 意味の説明を足す |
| 4. ソースからビルドする | 公式のコマンドを 1 行ずつ: `NAV_DISTRO` の置き換え、workspace と `src`、`git clone --branch`、`rosdep install` の各オプション、`colcon build --symlink-install`。`slam_toolbox` の rosdep のエラーは無視してよいこと。`rosdep` を初めて使う前の `sudo rosdep init`・`rosdep update`（ROS 2 の文書の手順）。PC が固まる・ビルドが止まるときの `--executor sequential` と `MAKEFLAGS=-j1`（ROS 2 の文書の対処と、作成時の経験） | 意味の説明と、rosdep の初期化と、止まるときの対処を足す |
| 5. ビルドした Nav2 を使う | `source ~/nav2_ws/install/setup.bash` の意味。どちらの Nav2 が使われるかの確かめ方（`ros2 pkg prefix`） | 確かめ方を足す |
| 6. 製品に組み込むなら | バイナリとソースのどちらを選ぶかの考え方（公式の原稿の範囲で書く） | 足す |
| 末尾 | 次のページ・出典・このページの用語 | — |

確かめ方の案: 読み取り（入っているパッケージの版、道具の場所、`ros2 pkg prefix`）と `git clone`・`rosdep install --simulate` は Claude が試す。`sudo rosdep init` と、足りない依存を apt で入れる `rosdep install` は環境を変えるので、ユーザーが行う（2026-11-22 にユーザーがターミナルで実行して確かめたので、確認待ちの一覧には載せない）。`colcon build` は 30 分を超えうるので、ユーザーに確認してから行う。node やシミュレーションは起動しない予定。

今の環境の事実（2026-11-22）: `colcon`・`rosdep`・`vcs` は `/usr/bin` にある。`rosdep` は初期化されていない（`/etc/ros/rosdep/sources.list.d/` が無い）。同じ日に、ユーザーが `sudo rosdep init` を、Claude が `rosdep update` を実行し、足りない依存 4 つをユーザーが `rosdep install` で入れた（QA 表）。

2026-11-22 に書き、`textbook-reviewer` のレビューの指摘を直した（QA 表）。ビルドした Nav2 は、画面なしで起動し、初期位置を与えて移動の側まで起動を終えたことを確かめた（Navigation Concepts の確認の 1 回め。QA 表）。画面と RViz の操作、目標を与えて走らせることは確かめていない。

## Navigation Concepts の構成案

元にする公式のページ: Getting Started / Navigation Concepts（`jazzy`、コミット `b22554c`）の 6 つの原稿（`index.md`・`ros2.md`・`behavior_trees.md`・`navigation_servers.md`・`state_estimation.md`・`environmental_representation.md`、計約 350 行。写しは `notes/sources/04_navigation_concepts/`）。到達点 2（Nav2 の部品が何をしているかを説明できる）。前提: Quickstart（動いたものを、ここで概念として整理する）。公式の原稿には実習のコマンドが無い。

| 節 | 中身 | 元の原稿 |
| --- | --- | --- |
| 冒頭 | 注記（出典・期待する結果の出どころ・Jazzy が前提）。Quickstart で動いたものの「中で何が起きていたか」を整理する、という導入 | 足す |
| 0. 学習目標と完了条件 | 到達点 2 に沿う | 足す |
| 1. 全体像 | BT navigator が action で各サーバー（planner・controller・smoother・behavior・route）を呼び、各サーバーが costmap を持ち、lifecycle manager が全体を起動する、の 1 枚の図。Quickstart の 6 節の node の一覧と対応させる | 足す（公式の各ページの要点を 1 枚に） |
| 2. ROS 2 の仕組み: action | 長い仕事を頼む仕組み（要求・途中経過・結果）。`NavigateToPose`。クライアントの受け取り方（コールバックと future）は、C++ の文法を知る読者向けに最小限 | `ros2.md` |
| 3. ROS 2 の仕組み: lifecycle node と bond | 状態の遷移（unconfigured → inactive → active → finalized）と `on_configure`・`on_activate`。lifecycle manager と bond（落ちたら全体を止める） | `ros2.md` |
| 4. behavior tree | 有限状態機械との対比、BehaviorTree.CPP V4、XML の木と node のプラグイン、subtree として上位の木に入れられること | `behavior_trees.md` |
| 5. 各サーバー | planner・controller・smoother・behavior（recovery）・route、プラグインと名前（`FollowPath` など）、costmap を 1 つのサーバーで共有する理由、ロボットの外形（footprint）、waypoint following | `navigation_servers.md` |
| 6. 位置の推定 | REP 105 の `map` → `odom` → `base_link` → センサーの座標系。`map` → `odom` は AMCL・SLAM、`odom` → `base_link` は odometry（robot_localization で複数のセンサーを合わせる）。LIDAR は必須ではない | `state_estimation.md` |
| 7. 環境の表し方 | costmap とその層（layer）、costmap filter（立入禁止・速度制限など）、そのほかの表し方 | `environmental_representation.md` |
| 8. 製品に組み込むなら | waypoint following の 2 つの考え方（ロボットは単純で配車が賢い／ロボットが賢い）、自分のセンサーで REP 105 の座標系をそろえること、lifecycle で起動と停止を決まった順にすること | `navigation_servers.md`・`state_estimation.md`・`ros2.md` から |
| 末尾 | 次のページ・出典・このページの用語 | — |

公式の動画（Nav2 Academic Overview）と画像は載せず、リンクで案内する。BehaviorTree の本（arXiv）や REP 105 などの外部の資料は、公式と同じくリンクで案内する。

## トップのページ（`index.html`）に書くこと

2026-11-21 に作った（レビュー済み）。次の 4 つを載せている。ページを足したら、読む順番の表も直す。到達点は、読者を迎えるまで載せない。

- 「作成中で、まだ読者の案内はしていない」旨（`CLAUDE.md` の「当面と読者を迎える時期」）
- 読む順番（範囲と順番の表）
- 期待する結果の方針（各ページでは繰り返さない）
- `# T1`・`# T2` の意味

## 確認待ちの一覧

ユーザーの確認が要る重大な部分だけを載せる（`CLAUDE.md` の「役割分担」）。対象は、読者がそこで止まると先へ進めない手順と、読者の環境を壊しうる手順。

確かめたら、`[ ]` を `[x]` にする。気づいたことがあれば、項目の下に一言書く。Claude は次の作業のときに `[x]` の項目を見つけ、書かれたことをページに反映してから、項目を消す。

- [ ] 環境: Quickstart の起動（`ros2 launch nav2_bringup tb3_simulation_launch.py headless:=False`）で Gazebo と RViz2 の画面が出て、RViz2 で初期位置と目標を指定するとロボットが目標へ動く（画面を出した形での確認。画面なしの形は確かめ済み）
- [ ] 環境構築の 2 節〜5 節・8 節: 新しい WSL のディストリビューション（または新しい PC）で、導入の手順を頭から通せるか。とくに `wsl --list --online` に `Ubuntu-24.04` があるか、初回のユーザーの作成、`ros2-apt-source` の取得、`gz sim empty.sdf` で Gazebo の画面が開くか（読者の環境を変える手順で、Claude は頭から試せないため）
- [ ] Quickstart の 2 節: `sudo apt update`・`sudo apt upgrade`・`sudo apt install …` の手順と、版の確かめ方の表示が本文と合っているか（読者の環境を変える手順のため）
- [ ] Quickstart の 3〜5 節と 7 節: 画面の表示と操作が本文と合っているか。とくに、RViz のツールバーのボタン名（「2D Pose Estimate」「Nav2 Goal」）、左下の Nav2 の欄（Startup と取り消しのボタン）、起動直後の地図の見え方、初期位置を与えた後の particle cloud と costmap、Ctrl+C で Gazebo と RViz のウィンドウが閉じること。あわせて、4 節・5 節に差し込む画面の写真を撮る（写り込みに注意）
- [ ] Local Installation の 5 節: `source ~/nav2_ws/install/setup.bash` の後に Quickstart の 3 節の `ros2 launch …` を実行し、ビルドした Nav2 で同じように動くこと（作成時は、画面なしで移動の側まで起動を終えたことだけを確かめた。画面と RViz の操作、目標を与えて走らせることは確かめていない）
- [ ] Navigation Concepts の 2 節・3 節: ビルドした Nav2（`~/nav2_ws` を読み込んだ環境）で起動したときも、`ros2 action list` と `ros2 lifecycle get /amcl` の表示が出ること（作成時に一度、Claude のシェルがその環境を引き継いでいた回で、`action list` が空、`lifecycle get` が `Node not found` だった。原因は確かめていない）
- [ ] Local Installation の 4-5 節: PC ごと固まったときに、Windows の PowerShell の `wsl --shutdown` で WSL を止めて戻れること（作成時は PC の再起動で戻ったため、こちらは試していない）
- [ ] Dev Container の 3-2 節〜3-3 節: Docker Engine の導入（apt の取得元を足す・`docker` グループに入れる・`wsl --shutdown` で開き直す）を通し、`systemctl status docker` と `docker run hello-world` の表示が本文と合っているか（読者の環境を変える手順で、作成時は Docker が入っていなかったため、すべて想定で書いた）
- [ ] Dev Container の 3-4 節〜6 節: VS Code の拡張機能を入れ、`code .` → Reopen in Container で、container の作成と Nav2 のビルドが終わるか。左下の表示・ログのコマンド名・5 節の `ros2 pkg prefix nav2_bringup` の表示・プロンプトが `root@…` になること・`docker exec -it nav2 bash`・6 節の `docker volume ls` の volume の名前と image の名前が本文と合っているか。ビルドで PC が固まったときに、開き直して続きから進むか（どれも想定で書いた。ビルドは 1 時間を超えうる）
- [ ] Dev Container の末尾の片付け: `docker rm -f`・`docker volume rm`・`docker image rm` で、container・volume・image が消え、ソースのフォルダが残るか（読者の環境を壊しうる手順のため）
- [ ] Nav2 Behavior Trees の 4 節: RViz の 2D Pose Estimate で初期位置を与えた状態で、4-2 節のファイルを作り、4-3〜4-5 節の `ros2 action send_goal` の表示と T1 のログが本文と合っているか（作成時は画面を出さず、初期位置をコマンドで与えて確かめた。4-4 節・4-5 節の結果は位置と向きで変わりうるので、違ったときに本文の説明で迷わないかも見る）
- [ ] 用意されている木の 3 節: RViz の 2D Pose Estimate で初期位置を与えた状態で、3-2 節の `ros2 action send_goal /navigate_through_poses … --feedback` の表示（`number_of_poses_remaining` が 2 から 1 に減る）と T1 のログが本文と合っているか（作成時は画面を出さず、初期位置をコマンドで与えて確かめた）
- [ ] Setting Up The URDF の 5 節・6 節: `ros2 launch sam_bot_description display.launch.py` で RViz2 とスライダーの窓（Joint State Publisher）が開き、`sam_bot`（水色の台車・灰色の車輪・水色の球のキャスター）と、TF の軸と link の名前が見えるか。スライダーで左の車輪が回り、T2 の `tf2_echo` の向きが変わるか。6 節で Displays の RobotModel を開き、`Collision Enabled`・`Visual Enabled` を切り替えて、ぶつかる形が見えるか（図 2 の模式図と画面の並びの違いも見る）。T1 に `kdl_parser` の警告が出ないか（作成時は画面を出さず、スライダーの代わりに `ros2 topic pub` で確かめた。画面の見え方はどれも想定）。あわせて、5-1 節・6 節に差し込む画面の写真を撮る（写り込みに注意）
- [ ] Setting Up The SDF の 5 節: SDF に変えた後の `ros2 launch sam_bot_description display.launch.py` で、RViz2 に Setting Up The URDF の章と同じ形の `sam_bot` が描かれるか（車輪は少し明るい灰色）。スライダーの窓にエラーが出ず、スライダーで左の車輪が回るか。T1 に `kdl_parser` の警告が出るか。図 1（流れの図）の文字が箱からはみ出していないか

## Pages に載せた後に確かめること

2026-11-21 に Pages で公開し、ユーザーが確かめた（トップのページが開くこと、トップの表の後のリンクから用語集が開くこと、用語集に共通の枠が当たり `<title>` が「用語集」になること、環境構築と Quickstart の帯の色〈`assets/site.css` の読み込み〉、ライトとダークの見た目）。次はまだ確かめていない。

- ページの間のリンクの全体（`CLAUDE.md` の「ファイル名」のとおり、まとまったところで確かめる）
- docs.ros.org のリンク（`index.html` と `00_setup.html` の出典）がブラウザで開くこと（公開前の点検では、ボット対策のため GitHub の原稿の同じパスで代わりに確かめた）
- `_config.yml` の `exclude` に書いたもの（`CLAUDE.md`・`README.md`・`docs/`・`tools/` の中のファイル）の URL が、サイトで開けないこと
- スマートフォンの幅で、本文・表・コマンドの箱・図が崩れず、横に長いものが箱の中だけで横にスクロールすること
- 共通の枠に足した AI の注記と商標の注記が、用語集の末尾に出ること
- 2026-11-28 に Navigation Concepts を `04_navigation_concepts.html` に改め、Dev Container（`03_devcontainer_guide.html`）を足した。トップの表・Local Installation の末尾・用語集のリンクが、新しい名前で開くこと
- `07_setup_transforms.html` の図 1（横から見たロボットと座標系の木）で、文字・線・箱が重ならず、ライトとダークの両方で点と点線が見えること（作成時の PC に図を描く道具が無く、座標と文字の幅の見積もりで重ならないことだけを確かめた。いちばん近いのは「前へ 0.1 m」とセンサーの箱、`base_link` と車輪で、間は約 4〜5）
- `08_setup_urdf.html` の図 1（横と上から見た `sam_bot`）と図 2（Displays の欄の模式図）で、文字・線・円が重ならず、ライトとダークの両方で点・点線・塗りつぶしたチェックの四角が見えること（座標と文字の幅の見積もりだけで確かめた。いちばん近いのは、横から見た図の「0.15 m」とキャスターの円で、間は約 5）

Markdown のページや共通の枠を新しく足したら、ここに書いて、載せた後に確かめてもらう。

## 公開前の点検で扱う点

2026-11-21 の最初の push の前の `public-release-review` で、次のとおり片付けた（QA 表の同じ日の「公開前の点検」の行）。

- `docs/qa_log.md` の、公開しない申し送り（`notes/`）の節への参照と、作成した PC の環境に触れるわずかな記述は、そのまま残すと決めた。
- `00_setup.html` と `index.html` の出典の著作者の表示を、元のリポジトリの表示（ROS 2 の文書の設定の `Open Robotics`、Gazebo の文書の `Open Robotics`・`Gazebo Team`、WSL の文書のコードの `Copyright (c) Microsoft Corporation`）に合わせて仕上げた。
