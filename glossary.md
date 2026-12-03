# 用語集

Nav2 日本語ガイド（非公式・作成中）の本文に出てきた用語を、短い意味とともに並べる。各ページでも、用語が初めて出てきた場所で意味を 1 文で書いている。ここは、読み返すときに引くための一覧である。

「元の語」は、用語の元になった英語とその短い意味で、覚えるための手がかりとして書いている。

| 用語 | 元の語 | 意味 | 初出 |
| --- | --- | --- | --- |
| action（ROS 2） | action〈行動〉 | ROS 2 で、時間のかかる依頼（目標まで行く、など）を送り、途中の経過と最後の結果を受け取る仕組み | [Quickstart の 5 節](01_quickstart.html#s5) |
| action（BT の節） | action〈行動〉 | behavior tree で、実際の仕事をする節。Nav2 では、多くが planner・controller などのサーバーを ROS 2 の action で呼ぶ | [Nav2 Behavior Trees の 1 節](05_nav2_behavior_trees.html#s1) |
| action client・action server | action ＋ client〈依頼する側〉・server〈受ける側〉 | ROS 2 の action で、依頼を送る側と、受けて仕事をする側 | [Navigation Concepts の 2 節](04_navigation_concepts.html#s2) |
| AMCL | Adaptive Monte Carlo Localization の略 | Nav2 で、レーザーで測った周囲の距離と地図を照らし合わせ、地図の上のロボットの位置を推定する node | [Quickstart の 3 節](01_quickstart.html#s3) |
| base_footprint | base〈土台〉＋ footprint〈足跡〉 | ロボットの中心（`base_link`）を地面に投影した点に置く、形を持たない座標系。地面の上の 2 次元の位置を扱うパッケージ（AMCL など）が使う | [Setting Up Transformations の 4 節](07_setup_transforms.html#s4) |
| behavior | behavior〈振る舞い〉 | Nav2 の behavior_server が受け持つ動き。主な用途は、困った状況から抜け出すための動き（recovery。その場で回る・下がる・待つなど）で、それに限らず、costmap などの重い資源を共有したい動きを置ける | [Navigation Concepts の 5 節](04_navigation_concepts.html#s5) |
| behavior tree | behavior〈振る舞い〉＋ tree〈木〉 | やるべき仕事を木の形に並べて、複雑な手順を組み立てる方法。Nav2 では bt_navigator が XML で書かれた木を進める | [Navigation Concepts の 4 節](04_navigation_concepts.html#s4) |
| bind mount | bind〈結びつける〉＋ mount〈取り付ける〉 | 手元のフォルダを、Docker の container の中の別の場所に見せる仕組み。どちらから直しても同じファイルが変わる | [Dev Container の 1 節](03_devcontainer_guide.html#s1) |
| blackboard | blackboard〈黒板〉 | behavior tree の節どうしが値を受け渡す共有の置き場。XML では `{path}` のように波かっこで書く | [Nav2 Behavior Trees の 1 節](05_nav2_behavior_trees.html#s1) |
| bond | bond〈きずな、結びつき〉 | Nav2 の lifecycle manager とサーバーの間のつながりを見張る仕組み。サーバーが落ちると、lifecycle manager が受け持つサーバーをすべて止めて片づけ、落ちたサーバーが起動し直されて戻れば、全体をもう一度起動する | [Navigation Concepts の 3 節](04_navigation_concepts.html#s3) |
| bt_navigator | behavior tree ＋ navigator〈道案内をするもの〉 | 目標を `navigate_to_pose` などの action で受け取り、behavior tree に沿って各サーバーに仕事を頼む Nav2 の node | [Navigation Concepts の 1 節](04_navigation_concepts.html#s1) |
| canonical link | canonical〈基準の〉＋ link | SDF の model で、model の基準にする link。`sdformat_urdf` は、これを URDF の木の根にする | [Setting Up The SDF の 1 節](09_setup_sdf.html#s1) |
| colcon | collective construction〈まとめて組み立てる〉の略 | 複数の ROS 2 のパッケージを、依存の順にまとめてビルドする道具 | [環境構築の 5 節](00_setup.html#s5) |
| collision_monitor | collision〈衝突〉＋ monitor〈見張るもの〉 | Nav2 の node。ロボットに渡す直前の速度の指令を見て、ぶつかりそうなら速さを落としたり止めたりする | [Quickstart の 6 節](01_quickstart.html#s6) |
| condition（BT の節） | condition〈条件〉 | behavior tree で、条件を確かめるだけの節。成り立てば SUCCESS、成り立たなければ FAILURE を返す | [Nav2 Behavior Trees の 1 節](05_nav2_behavior_trees.html#s1) |
| container（ROS 2） | container〈入れ物〉 | ROS 2 で、複数の node を 1 つのプロセスの中にまとめて動かす入れ物（component container）。Quickstart の launch file の既定では、Nav2 の node が `nav2_container` にまとめられる | [Quickstart の 6 節](01_quickstart.html#s6) |
| container（Docker） | container〈入れ物〉 | image を元に動かす、ほかから切り離された環境。中のプログラムからは、自分だけの OS があるように見える | [Dev Container の 1 節](03_devcontainer_guide.html#s1) |
| contextual recovery | contextual〈その場の状況に応じた〉＋ recovery〈回復〉 | behavior tree で、経路の計算や追従が失敗したとき、その失敗に合った立て直し（global costmap を消す・local costmap を消す）をその場で試すこと | [Nav2 Behavior Trees の 5-2 節](05_nav2_behavior_trees.html#s5-2) |
| control（BT の節） | control〈制御〉 | behavior tree で、複数の子をどの順に tick するかを決める節（`PipelineSequence`・`RecoveryNode` など） | [Nav2 Behavior Trees の 1 節](05_nav2_behavior_trees.html#s1) |
| controller | controller〈制御するもの〉 | Nav2 で、planner の経路に沿って走るための速度の指令を、周期ごとに計算する部品。local costmap を使う | [Navigation Concepts の 5 節](04_navigation_concepts.html#s5) |
| costmap | cost〈費用。ここでは危険の度合い〉＋ map〈地図〉 | ロボットがぶつかる危険の大きさを、地図のマスごとに表したもの。Nav2 はこれを見て経路を考える | [Quickstart の 3 節](01_quickstart.html#s3) |
| costmap filter | costmap ＋ filter〈ふるい、こし器〉 | 地図に付けた印（filter mask）を読んで、印に応じて costmap や振る舞いを変える layer。立ち入り禁止・速度の制限などに使う | [Navigation Concepts の 7 節](04_navigation_concepts.html#s7-1) |
| daemon | daemon〈守護の精霊〉。裏で動き続けるプログラムを指す | `ros2` コマンドが裏で使う、node や topic の一覧を覚えておく補助のプロセス（`_ros2_daemon`）。次のコマンドを速く動かすために、コマンドが終わっても残る | [Quickstart の 6 節](01_quickstart.html#s6) |
| decorator（BT の節） | decorator〈飾るもの〉 | behavior tree で、1 つの子を包んで tick の送り方を変える節（`RateController` など） | [Nav2 Behavior Trees の 1 節](05_nav2_behavior_trees.html#s1) |
| dev container | development〈開発〉＋ container | 開発に要る道具と依存をすべて入れた Docker の container。設定はプロジェクトの `.devcontainer/devcontainer.json` に書く | [Dev Container の冒頭](03_devcontainer_guide.html) |
| Dockerfile | Docker ＋ file | Docker の image の作り方を、順に書いたファイル | [Dev Container の 1 節](03_devcontainer_guide.html#s1) |
| durability | durability〈耐久性、持続〉 | ROS 2 の QoS の 1 つで、後から購読を始めた node にも最後に配った値を届けるか。届けるものを transient local、届けないものを volatile と呼ぶ | [Setting Up Transformations の 3-4 節](07_setup_transforms.html#s3-4) |
| exec_depend | execution〈実行〉＋ depend〈依存する〉 | `package.xml` に書く、パッケージを動かすときに要る別のパッケージ。rosdep が入れるものを決めるのに使う | [Setting Up The URDF の 4-1 節](08_setup_urdf.html#s4-1) |
| feedback | feedback〈帰ってくる知らせ〉 | ROS 2 の action で、仕事の途中に action server から届く経過の知らせ。Nav2 の目標では、今の位置・残りの道のり・回復の回数などが入る | [Navigation Concepts の 2 節](04_navigation_concepts.html#s2) |
| filter mask | filter〈ふるい〉＋ mask〈覆い〉 | 地図の画像に、立ち入り禁止・速度の制限などの印を付けたもの。costmap filter が読む | [Navigation Concepts の 7 節](04_navigation_concepts.html#s7-1) |
| Fixed Frame | fixed〈固定した〉＋ frame | RViz で、画面に描くものをどの座標系から見た位置で描くかの設定 | [Setting Up The URDF の 4-3 節](08_setup_urdf.html#s4-3) |
| footprint | footprint〈足跡、設置面〉 | costmap が使うロボットの外形。半径 `robot_radius` の円か、点の並びの多角形で表す | [Navigation Concepts の 5 節](04_navigation_concepts.html#s5-1) |
| frame | frame〈枠組み〉 | 座標系。位置を測るときの原点と軸の向き。`map`・`odom`・`base_link` など、名前で区別する | [Navigation Concepts の 6 節](04_navigation_concepts.html#s6) |
| future | future〈未来〉 | 頼んだ結果を「後で受け取る約束」として表すもの。結果が出るまで待つことも、待たずにほかの処理を進めることもできる | [Navigation Concepts の 2 節](04_navigation_concepts.html#s2) |
| Gazebo | gazebo〈あずまや、見晴らし台〉 | ロボットと、ロボットが走る世界を計算で再現するシミュレーター。この教材では Harmonic という版を使う | [環境構築の 1 節](00_setup.html#s1) |
| image | image〈像、写し〉 | Docker の container の元になる、ファイルとプログラムの一式 | [Dev Container の 1 節](03_devcontainer_guide.html#s1) |
| IMU | Inertial Measurement Unit〈慣性計測装置〉の略 | 加速度と角速度（回る速さ）を測るセンサー。odometry の材料に使う | [Navigation Concepts の 6 節](04_navigation_concepts.html#s6) |
| joint（URDF と SDF） | joint〈つなぎ目、関節〉 | URDF（と SDF）で、2 つの link をつなぐもの。親から見た子の位置と、動き方（動かない `fixed`・回り続ける `continuous`・決めた範囲で回る `revolute` など）を書く | [Setting Up The URDF の 1 節](08_setup_urdf.html#s1) |
| joint_state_publisher | joint ＋ state〈状態〉＋ publisher〈配るもの〉 | URDF（または SDF）の固定でない joint の今の角度を `/joint_states` に配る node。スライダーの窓の付いた `joint_state_publisher_gui` もある | [Setting Up The URDF の 5-2 節](08_setup_urdf.html#s5-2) |
| kdl_parser | KDL（Kinematics and Dynamics Library）＋ parser〈読み取るもの〉 | `robot_state_publisher` の中で、読んだロボットの記述を計算用の木に変える部品。根の link に重さの欄があると警告を出す | [Setting Up The URDF の 6 節](08_setup_urdf.html#s6) |
| launch file | launch〈始動する〉＋ file〈ファイル〉 | どの node を、どの設定で起動するかを書いたファイル。`ros2 launch` で、書かれた node をまとめて起動する。Python・XML・YAML で書ける | [Quickstart の 2 節](01_quickstart.html#s2) |
| layer | layer〈層〉 | costmap を作るために重ねる 1 枚 1 枚。地図・障害物・ふくらませた値などを、それぞれの plugin が取り込む | [Navigation Concepts の 7 節](04_navigation_concepts.html#s7) |
| LIDAR | Light Detection And Ranging の略 | レーザーの光を周りに当て、跳ね返った光から距離を測るセンサー | [Navigation Concepts の 6 節](04_navigation_concepts.html#s6) |
| lifecycle manager | lifecycle ＋ manager〈管理するもの〉 | Nav2 で、各サーバー（lifecycle node）の状態を順に進めて、起動と終了を受け持つ node | [Quickstart の 3 節](01_quickstart.html#s3) |
| lifecycle node | lifecycle〈一生、生涯〉＋ node | 起動と終了の手順を、unconfigured・inactive・active・finalized の状態の移り変わりとして持つ ROS 2 の node。managed node とも呼ぶ | [Navigation Concepts の 3 節](04_navigation_concepts.html#s3) |
| link（URDF） | link〈輪、つなぐもの〉 | URDF で、ロボットの 1 つの部品（形の変わらない塊）。link ごとに 1 つの座標系ができる | [Setting Up The URDF の 1 節](08_setup_urdf.html#s1) |
| locale | locale〈場所、地域〉 | 言語や文字の符号化など、地域ごとの設定。ROS 2 は UTF-8 の locale を前提にする | [環境構築の 3 節](00_setup.html#s3) |
| mixin | mix in〈混ぜ込む〉 | colcon で、よく使うビルドの指定に名前を付けたもの（`release`・`ccache` など） | [Dev Container の 5 節](03_devcontainer_guide.html#s5) |
| model（SDF） | model〈模型〉 | SDF で、世界の中に置く 1 つのロボットや物。中身は link と joint | [Setting Up The SDF の 1 節](09_setup_sdf.html#s1) |
| node | node〈結び目、節点〉 | ROS 2 で、1 つの役目を持つプログラムの単位 | [環境構築の 1 節](00_setup.html#s1) |
| odometry | odometry〈走った道のりを測ること〉 | 車輪の回転などから求めた、ロボットの移動量。ROS 2 では `odom` という名前の topic で流れることが多い | [Quickstart の 1 節](01_quickstart.html#s1) |
| overlay | overlay〈上に重ねるもの〉 | 元からある環境（underlay）の上に重ねて読み込む workspace。同じ名前のパッケージは overlay のものが優先される | [Local Installation の 5 節](02_local_installation.html#s5) |
| package.xml | package〈パッケージ〉＋ XML〈ファイルの書式〉 | ROS 2 のパッケージの名前・版・依存するものを書いたファイル。rosdep はこれを読んで、足りない依存を入れる | [Local Installation の 4-3 節](02_local_installation.html#s4-3) |
| parameter | parameter〈媒介変数、設定の値〉 | node が外から受け取る設定の値。起動時にファイル（Nav2 では `nav2_params.yaml` など）で与えることが多い | [Quickstart の 3 節](01_quickstart.html#s3) |
| particle cloud | particle〈粒子〉＋ cloud〈雲〉 | AMCL が考えている「ロボットがいるかもしれない位置」の候補の集まり。RViz では小さな矢印の群れとして描かれる | [Quickstart の 4 節](01_quickstart.html#s4) |
| planner | planner〈計画するもの〉 | Nav2 で、目標までの経路を計算する部品。global costmap を使う | [Navigation Concepts の 5 節](04_navigation_concepts.html#s5) |
| plugin | plugin〈差し込むもの〉 | 実行時に読み込む部品のライブラリ。ROS 2 の pluginlib の仕組みで、Nav2 のサーバーや costmap の layer は、計算を plugin に任せる | [Navigation Concepts の 4 節](04_navigation_concepts.html#s4) |
| plugin（Gazebo） | plugin〈差し込むもの〉 | Gazebo に機能（車輪を回す、センサーの値を出す、など）を足す部品。SDF の中に書く | [Setting Up The SDF の 1 節](09_setup_sdf.html#s1) |
| pose（SDF） | pose〈姿勢、構え〉 | SDF で、位置と向きを x・y・z・roll・pitch・yaw の 6 つの数で書く要素。`relative_to` の属性で、何から見た位置かを決める | [Setting Up The SDF の 3 節](09_setup_sdf.html#s3) |
| QoS | Quality of Service〈サービスの質〉の略 | ROS 2 で、topic の届け方を決める設定の組。後から購読を始めた node にも最後の値を届けるか（durability）などを決める | [Setting Up Transformations の 3-4 節](07_setup_transforms.html#s3-4) |
| quaternion（四元数） | quaternion〈4 つ組。ラテン語の quaternio から〉 | 向き（回転）を x・y・z・w の 4 つの数で表す書き方。(0, 0, 0, 1) は回転していないことを表す | [Setting Up Transformations の 3-1 節](07_setup_transforms.html#s3-1) |
| recovery | recovery〈回復〉 | 困った状況から抜け出すための動き。Nav2 では、costmap を消す・その場で回る・下がる・待つなどを、behavior tree の中で試す | [Navigation Concepts の 4 節](04_navigation_concepts.html#s4) |
| REP | ROS Enhancement Proposal の略 | ROS の新しい機能や決まりを提案したり、利用者に情報を伝えたりする設計の文書。番号で呼ぶ。座標系の名前（REP 105）や単位と向き（REP 103）の決まりもその 1 つ | [Navigation Concepts の 6 節](04_navigation_concepts.html#s6) |
| robot_state_publisher | robot〈ロボット〉＋ state〈状態〉＋ publisher〈配るもの〉 | ロボットの形（URDF。`sdformat_urdf` があれば SDF も）を読み、各部品の位置関係を tf として配る node | [Quickstart の 1 節](01_quickstart.html#s1) |
| ROS_AUTOMATIC_DISCOVERY_RANGE | ROS ＋ automatic〈自動の〉＋ discovery〈見つけること〉＋ range〈範囲〉 | ROS 2 の環境変数。node がほかの node を探す範囲を決める。`LOCALHOST` にすると、その PC の中だけを探す | [Quickstart の 6 節](01_quickstart.html#s6) |
| ROS_DOMAIN_ID | ROS ＋ domain〈領域〉＋ ID | ROS 2 の環境変数。同じ番号の node どうしだけがやり取りする | [Setting Up Transformations の 3-2 節](07_setup_transforms.html#s3-2) |
| ros_gz_bridge | ROS ＋ gz（Gazebo）＋ bridge〈橋〉 | Gazebo と ROS 2 の間でデータを受け渡す node。Gazebo の値を ROS 2 の topic として出し、ROS 2 の速度の指令を Gazebo に渡す | [Quickstart の 1 節](01_quickstart.html#s1) |
| rosdep | ROS ＋ dependency〈依存〉 | ソースのパッケージが必要とするほかのパッケージを調べ、apt でまとめて入れる道具 | [環境構築の 5 節](00_setup.html#s5) |
| rosdep key | rosdep ＋ key〈鍵、見出しの名前〉 | パッケージが求めるものの名前（`package.xml` に書かれている）。rosdep が対応表で apt のパッケージの名前に置き換える | [Local Installation の 4-2 節](02_local_installation.html#s4-2) |
| route | route〈道順〉 | Nav2 で、あらかじめ用意した道のグラフの上で道順を計算する部品（route_server） | [Navigation Concepts の 5 節](04_navigation_concepts.html#s5) |
| RPY | roll・pitch・yaw の頭文字 | 向きを、x・y・z の軸のまわりの回転の角度で表す書き方 | [Navigation Concepts の 6 節](04_navigation_concepts.html#s6) |
| RViz | ROS visualization〈ROS の可視化〉の略 | ROS 2 のデータ（地図・ロボットの位置・経路など）を画面に描く道具 | [環境構築の 2 節](00_setup.html#s2) |
| SDF | Simulation Description Format の略 | Gazebo などのシミュレーターが読む、ロボットと周りの世界を書く XML の書式 | [Setting Up The URDF の 1 節](08_setup_urdf.html#s1) |
| sdformat_urdf | SDFormat ＋ URDF | `urdf` のライブラリの読むための部品の 1 つ。根の要素が `<sdf>` の記述を、URDF を読んだときと同じ形のデータに変え、`robot_state_publisher` などに SDF を読ませる | [Setting Up The SDF の 1 節](09_setup_sdf.html#s1) |
| service | service〈奉仕、役務〉 | ROS 2 で、依頼を送ると答えが 1 回返って終わる仕組み。action と違い、途中の経過は返らない | [Nav2 Behavior Trees の 2 節](05_nav2_behavior_trees.html#s2) |
| SLAM | Simultaneous Localization and Mapping〈位置の推定と地図づくりを同時に行う〉の略 | 自分の位置を推定しながら地図を作る方法。Nav2 の既定は SLAM Toolbox | [Navigation Concepts の 6 節](04_navigation_concepts.html#s6) |
| smoother | smoother〈なめらかにするもの〉 | Nav2 で、planner の経路のぎざぎざや急な向きの変化をならす部品 | [Navigation Concepts の 5 節](04_navigation_concepts.html#s5) |
| spin（ROS 2） | spin〈回る〉 | ROS 2 で、node を回し続けて、届いた topic・action の結果などの処理（コールバック）を呼ばせること。behavior の Spin（その場で回る動き）とは別のもの | [Navigation Concepts の 2 節](04_navigation_concepts.html#s2) |
| stage | stage〈段階〉 | Dockerfile で、image を作る手順を区切った 1 つ 1 つ。前の stage の image に足していき、使う stage を選べる | [Dev Container の 4 節](03_devcontainer_guide.html#s4) |
| static transform（固定の変換） | static〈動かない〉＋ transform〈変換〉 | 時間がたっても変わらない座標系どうしの関係（固定の変換）。`/tf_static` の topic で配る | [Setting Up Transformations の 3 節](07_setup_transforms.html#s3) |
| subtree | sub〈下の〉＋ tree〈木〉 | behavior tree の中に、別の木をひとまとまりの部分（部分木）として入れたもの | [Navigation Concepts の 4 節](04_navigation_concepts.html#s4) |
| systemd | system ＋ daemon の d | Ubuntu で、裏で動くプログラム（Docker Engine など）を起動・管理する仕組み | [Dev Container の 3-1 節](03_devcontainer_guide.html#s3-1) |
| tf | transform〈変換〉の略 | 座標系どうしの位置関係。また、それを配る ROS 2 の仕組みと topic の名前 | [Quickstart の 1 節](01_quickstart.html#s1) |
| tf2 | tf（transform）の 2 代め | ROS 2 で、座標系どうしの関係を木の形で持ち、任意の 2 つの座標系の間の変換を計算するライブラリ | [Navigation Concepts の 6 節](04_navigation_concepts.html#s6) |
| tick | tick〈時計のカチッという音〉 | behavior tree で、根から節へ送る「動け」という合図。受けた節は SUCCESS・FAILURE・RUNNING のどれかを返す | [Nav2 Behavior Trees の 1 節](05_nav2_behavior_trees.html#s1) |
| topic | topic〈話題〉 | ROS 2 で、node どうしが決まった型のデータを流す、名前つきの通り道 | [環境構築の 7 節](00_setup.html#s7) |
| underlay | underlay〈下に敷くもの〉 | overlay の下にある元からの環境。apt で入れた ROS 2（`/opt/ros/jazzy`）など | [Local Installation の 5 節](02_local_installation.html#s5) |
| URDF | Unified Robot Description Format の略 | ロボットの形（部品の大きさとつながり方）を記述するファイルの書式 | [Quickstart の 8 節](01_quickstart.html#s8) |
| use_sim_time | use simulation time〈シミュレーションの時刻を使う〉 | node が、シミュレーターの時計（`/clock`）を使うかどうかの設定 | [Quickstart の 8 節](01_quickstart.html#s8) |
| vcstool | version control system〈版の管理の仕組み〉＋ tool〈道具〉 | 複数の Git のリポジトリを、一覧のファイルからまとめて取得する道具。コマンドは `vcs` | [環境構築の 5 節](00_setup.html#s5) |
| velocity_smoother | velocity〈速度〉＋ smoother〈なめらかにするもの〉 | Nav2 の node。速度の指令の急な変化をならす | [Quickstart の 6 節](01_quickstart.html#s6) |
| volume | volume〈巻、容量〉 | Docker の container の外に置かれ、container を消しても残る保存場所 | [Dev Container の 1 節](03_devcontainer_guide.html#s1) |
| waypoint following | waypoint〈経由地〉＋ following〈たどること〉 | 複数の目的地を順に回る機能。各地点での仕事を plugin で差し込める | [Navigation Concepts の 5 節](04_navigation_concepts.html#s5-2) |
| workspace | workspace〈作業場〉 | ROS 2 のソースを置いてビルドするための決まった形のフォルダ。`src` にソースを置き、colcon が `build`・`install`・`log` を作る | [Local Installation の 2 節](02_local_installation.html#s2) |
| WSL2 | Windows Subsystem for Linux 2 の略 | Windows の中で Linux を動かす、Microsoft の仕組み。Windows 11 では、Linux の画面のアプリも開ける（WSLg） | [環境構築の 1 節](00_setup.html#s1) |
| xacro | XML Macros の略 | URDF などの XML の中に、定数と繰り返しの部品（マクロ）を書けるようにする道具。使う前に `xacro` のコマンドで展開する | [Setting Up The URDF の 1 節](08_setup_urdf.html#s1) |
