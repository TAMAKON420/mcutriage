# GitHub非公開検証からv0.1.0公開まで

**現在はローカル準備のみです。GitHubへの作成・送信・一般公開は実行していません。**
以下は利用者の承認後に行う手順であり、この文書自体が送信の許可ではありません。
最初は必ず非公開リポジトリで確認し、一般公開は別途判断します。

## 0. 最終候補を確認する

- [検証記録](VALIDATION.ja.md)、[セキュリティ方針](../SECURITY.md)、[公開前レビュー](PREPUBLICATION_REVIEW.ja.md)を読む。
- 配布ファイルとチェックサム、ソース・画像・メタデータを確認する。私有ログ、venv、旧成果物、個人用ランチャーを入れない。
- 利用者は今回の成果物を個人制作として公開権限があると回答済み。対象範囲が変わる場合は学校・共同制作等の規則を改めて確認する。
- GitHubアカウント、公開に使うハンドル、GitHubの設定で表示されるnoreplyメールを決める。実名・学校名・個人メールを使う必要はない。
- 今回の候補で、通常のmacOSターミナルから必須GUIテストを実行する。最新のレイアウトを確認し、README掲載画像を更新する場合は合成ログで撮影して個人情報とメタデータを確認する。[今回の検証結果](REVIEW_UPDATE.ja.md)

## 1. ローカルGitの初回コミット（まだ実施していない）

公開候補を新しい作業フォルダへ展開し、READMEとpyprojectがあるフォルダだけを対象にします。親の作業フォルダを初期化しません。
`PUBLIC_HANDLE`と`NOREPLY_ADDRESS`は自分で決めた値に置換してから実行します。グローバル設定は変更しません。

```sh
git init -b main
git config --local user.name "PUBLIC_HANDLE"
git config --local user.email "NOREPLY_ADDRESS"
git add .
git diff --cached --name-only
git diff --cached --check
```

追加対象に.env、ログ、機器番号、venv、個人パス、秘密情報がないか、差分を目視確認します。
意図しないファイルがあればコミットしません。承認した内容で初回コミットします。

```sh
git commit -m "Prepare MCUTriage v0.1.0"
git log -1 --format=fuller
git status --short
git remote -v
```

コミットのauthor/committerとメールも公開対象です。正しい設定を確認する前にコミットを作らないでください。
今回の候補にはGit設定・履歴・remoteをコピーしていません。

## 2. 非公開リポジトリの作成（外部操作・別途許可が必要）

利用者が送信先のアカウントと**Private**を確認してからGitHubで新規リポジトリ`mcutriage`を作ります。
README・LICENSE・gitignoreの自動生成は選ばず、既存ローカル内容と重複させません。
[GitHub公式手順](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository)を参照します。

説明文の下書き:

```text
Read-only macOS troubleshooting for Arduino, ESP32 and M5Stack beginners.
Check USB serial ports and get next steps from IDE errors in English or Japanese.
```

Topics案: `arduino`, `esp32`, `m5stack`, `serial-port`, `troubleshooting`, `tkinter`, `python`, `macos`。
Privateは外部送信をしないという意味ではありません。この段階でもアップロードの承認が必要です。

## 3. 認証と初回push（まだ実施しない）

認証はGitHubの通常のログインや資格情報管理を使い、トークンをチャット・コマンド・remote URLに書きません。
`OWNER`を承認したアカウントに置換し、remoteが正しいことを確認してから送信します。

```sh
git remote add origin https://github.com/OWNER/mcutriage.git
git remote -v
```

送信承認を得た後だけ実行します。
pushでActionsが開始します。非公開リポジトリの無料利用枠と課金設定を、push前に確認します。[GitHub Actionsの利用枠](https://docs.github.com/en/billing/concepts/product-billing/github-actions)

```sh
git push -u origin main
```

## 4. 非公開のままGitHub Actionsを確認する

[Actionsの公式説明](https://docs.github.com/en/actions/get-started/quickstart)に沿い、対象コミットの実行を確認します。
現在のワークフローは、3OS×Python 3.11〜3.14の共通テスト、Linux仮想画面の必須GUIテスト、静的検査と配布ビルドを設定しています。
同名の過去実行やローカル成功を、今回のリモート成功に置き換えません。

- 全matrix、GUI、qualityジョブが成功していること。
- GUIは`MCUTRIAGE_REQUIRE_GUI=1`で、使えなければ失敗すること。
- build後にsdist所有者の正規化が実行されること。
- ワークフローの権限は`contents: read`、外部アクションは固定コミット、秘密情報は不要であること。
- 実行枠・利用プラン・組織のポリシーをアカウント側で確認すること。

失敗したら非公開のまま修正・再検証します。CIの成功は実機全般の証明ではありません。

## 5. 非公開リポジトリでReleaseを下書きする（送信承認後）

公開用の名前・メールを再確認したうえで、ローカルタグを作成します。

```sh
git tag -a v0.1.0 -m "MCUTriage v0.1.0"
```

タグの送信も外部操作なので、承認後にだけ行います。

```sh
git push origin v0.1.0
```

GitHubのReleasesで初期版のpre-releaseとしてタグ`v0.1.0`を選び、[リリースノート](RELEASE_NOTES_v0.1.0.md)を使って**Draft**を作ります。
ローカルで用意したソースZIP、正規化sdist、wheel、SHA256SUMSを添付します。生ログ・raw画像・未正規化tarを添付しません。
Draftの保存も添付アップロードも、未実行です。配布物のダウンロードとハッシュ照合は許可後に確認します。
Draftの操作は[GitHub公式のRelease手順](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository)を参照します。
ダウンロードした配布ファイルと`SHA256SUMS`を同じフォルダに置き、そのフォルダで照合します。

```sh
shasum -a 256 -c SHA256SUMS
```

すべて`OK`であることを確認します。ReleaseがDraft・Privateであることも別に確認し、ハッシュ一致だけで公開範囲や安全性を保証したとは扱いません。

## 6. 一般公開は別の判断にする

非公開検証が終わっても、勝手にPublicへ変更しません。
ソースだけでなく、非公開期間のIssue・PR・Discussion・Actionsログ・添付・コミット履歴に、個人情報や学校・共同制作の非公開情報が増えていないか再確認します。
公開権限・公開対象・セキュリティ報告経路・未検証事項を確認し、利用者から**一般公開の明示許可**を得た後で進めます。

GitHubのprivate vulnerability reportingは公開リポジトリ向けの機能です。[公式説明](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/report-privately)に従って一般公開時に有効化・動作確認するか、別の私的窓口を確定します。
非公開段階では、意図した関係者だけが読める連絡経路を使用し、通常Issueが自動的に秘密の報告窓口になるとは扱いません。
PyPI公開、署名・公証済みアプリ配布はこの初回GitHub公開とは別作業です。

## 最後に利用者が行うこと

1. 公開用GitHubハンドル・noreplyメールと、非公開の送信先を決める。
2. 最終候補・配布物・公開権限の範囲をレビューする。
3. 非公開リポジトリ作成と初回送信を行ってよいか、明示する。
4. 非公開CIとRelease下書きの結果を確認する。
5. 一般公開と正式Releaseについて、改めて判断・許可する。

公開後の30日間は、[利用者獲得計画](LAUNCH_PLAN.ja.md)に沿って導入時のつまずきと誤案内を把握します。
