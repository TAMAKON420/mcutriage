# MCUTriageの名称確認

確認日: 2026-12-22。表示名を**MCUTriage**、配布名・Pythonモジュール・起動コマンドを**mcutriage**に統一しました。
旧名BoardDoctorのフォルダと配布物はバックアップとして保持し、このフォルダを別に作成しています。

| 対象 | 検索・取得結果 |
| --- | --- |
| GitHub公開リポジトリ | [mcutriage in:name](https://api.github.com/search/repositories?q=mcutriage+in%3Aname)は0件、`incomplete_results: false` |
| GitHubのハイフン表記 | [mcu-triage in:name](https://api.github.com/search/repositories?q=mcu-triage+in%3Aname)は0件、`incomplete_results: false` |
| PyPI | [mcutriage](https://pypi.org/pypi/mcutriage/json)と[mcu-triage](https://pypi.org/pypi/mcu-triage/json)のメタデータはHTTP 404 |
| ウェブ | `"MCUTriage"`、`"mcutriage" site:github.com`、`"mcutriage" site:pypi.org`、`"MCUTriage" software github python`、`"mcutriage" package`で一致するプロジェクトを確認できず |

この範囲では改名を妨げる重複は見つかりませんでした。ただし、未索引・非公開の活動を網羅せず、名前の予約・将来の取得可能性・商標上の利用許可を保証しません。登録や予約は行っていません。

旧名を変更した理由は、[同名のPython OSS](https://github.com/kuangzhiqi/boarddoctor)と[ESP32診断用の同名公開プロジェクト](https://github.com/egorkutuzov18-creator/BoardDoctor)があり、用途や起動名の混同が起きるためです。比較先のコード・画像は利用していません。

公開前には、表示名、配布ファイル名、モジュール名、起動コマンド、GUI、テスト、CI、README、画像キャプションを再検索します。旧名の言及は、この移行履歴と出典URLに限定します。
