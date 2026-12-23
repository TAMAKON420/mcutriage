# 公開後30日の利用者獲得計画

最初の対象は、MacでArduino・ESP32・M5Stackを使い始め、USB接続やIDEのエラーで止まった人です。最初の体験は「具体的なエラーを貼り付け、次に確認することを一つ選べる」に絞ります。

| 公開後 | 行動候補 | 見る指標と判断 |
| --- | --- | --- |
| 0〜3日 | README冒頭に用途、macOS向け起動、エラー別ガイドを置き、GitHub Releasesに配布物を添付。公開用に検証し直した実画面を使用 | ダウンロードから起動まで、初見の人が自力で進めたか。止まった箇所があれば告知前に手順を直す |
| 4〜10日 | Arduino ForumのShowcaseかM5Stack CommunityのProjects Sharingで、規約と投稿先を確認し、エラー例を添えて一つの場所で共有 | 何を確認すればよいか伝わった報告を優先。複数人が同じ所で止まる場合は、まずガイドを修正 |
| 11〜20日 | 反応のあった相談をビルド、選択、USB認識、書き込み応答に整理。再現できる合成例を使い、誤診断から修正 | 環境、再現手順、期待結果の3点がそろう報告があるか。不足していればIssueフォームを改善 |
| 21〜30日 | 起動を妨げた問題、誤案内、説明の分かりにくさを集計し、次版で直す項目を3件以内に絞る | 目標例は初見3人のうち2人以上がガイドだけで起動し、次にすることを言えること。達成前の数字は検証結果として扱わない |

候補となる場所の公式案内。[Arduino Forumのガイドライン](https://forum.arduino.cc/guidelines) · [M5Stack Community](https://community.m5stack.com/)

投げかける質問は「どの手順で止まったか」「次に確認する操作が分かったか」の2つです。型番、OS、MCUTriageの版、合成例だけで再現できる場合はそれで十分です。個人名、学校名、連絡先、生ログは依頼しません。アプリに計測やユーザー登録は追加せず、GitHubの集計と自発的なフィードバックを使います。ダウンロード数や閲覧数は、起動成功や継続利用とは別に扱います。[GitHubの集計項目](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository)

## 告知に使える下書き

**日本語**

Arduino IDEの `exit status 1` から、どこを確認すればいいか迷ったことはありませんか。MCUTriageは、USBシリアル一覧と貼り付けたエラーを見比べて、次に確認する手順を日英で案内するmacOS向けのOSSです。アプリは機器へ書き込まず、ログを外部へ送りません。たとえば `no upload port provided` なら、IDEで書き込み先のポートを選ぶ手順を案内します。初見で詰まった手順や分かりにくい説明があれば、個人情報を省いた例で教えてもらえると助かります。

**English**

Stuck after Arduino IDE prints `exit status 1`? MCUTriage is an open-source macOS tool that shows your USB serial ports and explains what to check next for a pasted error, in English or Japanese. For example, `no upload port provided` points you to port selection. The app leaves the board untouched and keeps your logs on your computer. If the quick start or an explanation is unclear, a short synthetic example is welcome.

公開承認後、実際のReleaseとクイックスタートのURLを付けて使用します。投稿先と内容は投稿前に決めます。
