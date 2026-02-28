# launch_playground_cpp

## 概要

ROS2 Launchの基礎検証リポジトリ。

Launchを使って

- ノードの一括起動
- YAMLパラメータファイルの読み込み
- パッケージshare配下のファイル解決（FindPackageShare）

を確認する。

---

## 構成

- `launch/demo.launch.py` : 起動設計（LaunchDescription）
- `config/params.yaml` : パラメータ設定
- 起動対象ノード : `parameter_playground_cpp/parameter_node`

---

## 重要ポイント

Launch内でYAMLパスを相対指定すると、実行ディレクトリ基準になり見つからない場合がある。

本リポジトリでは `FindPackageShare` と `PathJoinSubstitution` を用いて  
パッケージshare配下の設定ファイルを確実に解決する。

---

## Run

```bash
ros2 launch launch_playground_cpp demo.launch.py
```

## 期待される挙動

parameter_node が params.yaml を読み込み、
- gain: 2.0 により値が2ずつ増加
- publish_rate_ms: 200 により200ms周期で出力
となる。