# 公開リリースの確認手順

MCUTriage v0.1.0は、非公開リポジトリでCIと添付ファイルを照合してから公開します。
公開前の比較には[初回のGitHub Actions実行](https://github.com/TAMAKON420/mcutriage/actions/runs/51243198539)を、
公開コミットの検証には[Actions一覧](https://github.com/TAMAKON420/mcutriage/actions)を参照してください。

## 配布ファイルとコミットをそろえる

1. Release対象のコミットを固定し、そのソースからsource ZIP、wheel、sdistを作ります。
2. sdistの所有者情報を `python scripts/normalize_sdist.py dist/mcutriage-0.1.0.tar.gz` で正規化します。
3. `SHA256SUMS` を生成し、ダウンロードした配布物を同じディレクトリに置いて照合します。

```sh
shasum -a 256 -c SHA256SUMS
```

checksumsが一致すること、Releaseのタグが検査したコミットを指すこと、
ソースZIPと配布物が同じ版であることを確認します。

## 公開前に点検する

- 対象コミットのmacOS・Windows・Linux共通テスト、Linux仮想画面GUI、品質・配布ビルドを確認します。自動化の結果は実機検証結果と区別します。
- コミットのauthor・committerには公開用ハンドルとGitHubのnoreplyメールを使用します。
- 履歴、画像、コード、Issue、PR、CIログ、Release添付を調べ、私有パス、連絡先、認証情報、機器の固有情報を公開物から除きます。
- リポジトリの公開範囲の変更とReleaseの公開は、承認された範囲で行います。公開時はGitHubのPrivate vulnerability reportingを有効にし、[SECURITY.md](../SECURITY.md)のリンクと一致することを確認します。
- 認証なしでREADME、Releaseページと配布物にアクセスできることを確認します。

[GitHubのRelease手順](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository) ·
[GitHubの非公開脆弱性報告の設定](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository)
