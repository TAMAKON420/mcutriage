# macOSでインストール・起動する手順

対象: Python 3.11以上とTkinterを使うmacOS。今回確認した組み合わせはPython 3.14.4 / Tcl/Tk 9.0です。
この手順は設定変更・ドライバー導入・基板への書き込みを行いません。

## 1. 通常のターミナルでPythonを確認する

Macの「ターミナル」アプリを開き、次を実行します。

```sh
python3 --version
python3 -m tkinter
```

小さなTkのテスト画面が開いたら閉じます。この画面が開くことと、Pythonからモジュールをインポートできることは別の確認です。
Pythonが3.11未満、見つからない、またはTkinterがない場合は、まずTk対応のPythonを準備します。
[Python公式macOS配布ページ](https://www.python.org/downloads/macos/)と[公式説明](https://docs.python.org/3/using/mac.html)を参照してください。
Pythonを複数入れている場合は、以降も同じPythonを使います。

## 2. プロジェクトのフォルダへ移動する

ZIPから展開した場合は、`README.ja.md`と`pyproject.toml`が入っている`MCUTriage`フォルダを使います。
ターミナルで `cd ` と入力し（末尾に半角空白）、そのフォルダをFinderからターミナルへドラッグしてReturnを押します。
パスをチャットやIssueに貼る必要はありません。

```sh
ls README.ja.md pyproject.toml
```

両方のファイル名が出れば、正しい場所にいます。

## 3. 専用のPython環境へ導入する

```sh
python3 -m venv .venv
.venv/bin/python -m pip install .
```

`pip install .`の末尾の`.`は「いまのフォルダのソースから導入する」という意味です。
PyPIの同名パッケージを指定する`pip install mcutriage`とは異なります。現段階ではこの名前での公開・予約をしていません。
アプリの依存はpyserialです。開発ツールは通常起動に不要です。

## 4. 起動する

```sh
.venv/bin/python -m mcutriage
```

まず基板を接続せず、画面と「USB・シリアル」「診断・次の手順」タブが表示されるか確認します。
Bluetoothなどのポートがある場合は、マイコン未接続でも一覧は空になりません。
起動時に既にあるポートは、接続履歴には数えません。

英語で起動する場合:

```sh
.venv/bin/python -m mcutriage --lang en
```

## 5. 次回の起動と終了

次回は同じフォルダに移動してから実行します。インストールは毎回不要です。

```sh
.venv/bin/python -m mcutriage
```

終了するときはウィンドウの閉じるボタンを使います。

## 起動できないとき

| 表示・状況 | 確認すること |
| --- | --- |
| `python3`がない、3.11未満 | Tk対応のPythonを準備し、同じ実行ファイルでvenvを作る |
| `No module named tkinter` / `_tkinter` | そのPythonのTk対応を確認する。別のPythonに付属するTkを混ぜない |
| `No module named mcutriage` | フォルダとvenvを確認し、`python -m pip install .`をやり直す |
| `No module named serial` | `serial`ではなく`pyserial`が必要。`python -m pip install .`と`python -m pip check`を確認する |
| ウィンドウ作成時に終了、`Abort trap`など | 同じPythonで`python -m tkinter`を通常のターミナルから試す。OSの保護機能を無効化しない |
| 自動テストだけGUIがスキップされる | 下記の必須GUIテストを通常のターミナルで実行し、スキップを成功として扱わない |
| ソース修正が反映されない | 通常インストールはコピーを使うため、修正後は再インストールする。開発時は`PYTHONPATH=src python -m mcutriage`でも確認できる |

今回、自動実行シェルでは最小の`tkinter.Tk()`もSIGABRT（終了コード-6）になりました。
別のPython 3.12でもAppleの画面関連サービスへの接続エラーがありました。
前回候補では、同じMacの通常ターミナルでTk画面・MCUTriage・全80テスト（GUI10件を含む）が動きました。今回候補のGUIは[再レビュー記録](REVIEW_UPDATE.ja.md)に記載のとおり未確認です。
実行経路による差は確認できていますが、どのOS制限が直接原因かまでは特定していません。
アプリの診断ロジックの不具合が原因だとは判断していません。

## 開発者向けのGUIテスト

```sh
.venv/bin/python -m pip install '.[dev]'
MCUTRIAGE_REQUIRE_GUI=1 .venv/bin/python -m pytest -q -ra
```

テスト用の画面が一時的に開閉します。ネットワーク利用とシリアルポートのオープンはテスト内で禁止しています。
`MCUTRIAGE_REQUIRE_GUI=1`は、Tkが使えないときにスキップではなく失敗にする指定です。
ソースのGUI変更を確認するため、pytestは`src`を優先して読みます。

初回GUIの実測結果と実機確認の範囲は[検証記録](VALIDATION.ja.md)を参照してください。
