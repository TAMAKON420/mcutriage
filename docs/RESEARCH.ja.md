# 類似OSSと差別化

調査日 2026-12-22〜23。公式README・ドキュメントで重なる用途を確認しました。各ツールの実機比較は行っていません。

| OSS | 確認した機能 | MCUTriageで補う体験 |
| --- | --- | --- |
| [Arduino serial-discovery](https://github.com/arduino/serial-discovery) | JSONでポート一覧、VID/PID、接続・切断イベントを通知。IDE向けの部品 | IDEを使い始める前にも開ける初心者向け診断画面 |
| [PlatformIO Core](https://github.com/platformio/platformio-core) / [device list](https://docs.platformio.org/en/stable/core/userguide/device/cmd_list.html) | シリアル・論理ドライブ・mDNS一覧、JSON出力 | USBと開発環境、貼り付けたエラーの説明を一画面に集約 |
| [pySerial](https://github.com/pyserial/pyserial) / [list_ports](https://pyserial.readthedocs.io/en/latest/tools.html) | 複数OSのポートとUSB属性の列挙、miniterm | 列挙結果を原因候補と具体的な確認手順につなぐ |
| [esptool](https://github.com/espressif/esptool) | Espressif SoCの書き込み・通信ユーティリティ | 書き込みやリセットを実行せず、ログの意味と次の確認を案内 |
| [Arduino IDE](https://github.com/arduino/arduino-ide) | 編集・ビルド・アップロード・シリアルモニター | IDE自体が使えないときにも独立した補助ツールとして利用 |
| [ESP Diagnostic Tool](https://github.com/romkey/ESP-Diagnostic-Tool) | ESP8266/ESP32上で動く診断ファームウェア。シリアル端末から操作 | PC側で起動するため、診断用ファームウェアを書き込む前の「書き込めない」を扱える |
| [esptool-js](https://github.com/espressif/esptool-js) | Web Serialを使うブラウザー内のEspressif書き込みライブラリ | ブラウザーのポート接続や書き込みを行わず、IDEで発生した失敗を読み解く |

差別化の軸は、オフラインの日英GUI、根拠と推測の区別、不明の明示、非侵襲の診断、編集可能な匿名化レポートの組み合わせです。個別機能の独自性や「世界初」は主張しません。

最初の利用者に届ける例は「`exit status 1`の前を読んで、ビルド・ポート・ボード応答のどこを見るか判断できる」です。[エラー解説](ERROR_GUIDE.md)をREADMEから直接読めるようにし、導入前でも役立つ情報にします。ポート表示の品目数や書き込み機能で競うための拡張は初回版に含めません。

## 診断知識の一次資料

- [Arduino: avrdude errors](https://support.arduino.cc/hc/en-us/articles/4401874331410--Error-avrdude-when-uploading)
- [Arduino: upload troubleshooting](https://support.arduino.cc/hc/en-us/articles/4403365313810-If-your-sketch-doesn-t-upload)
- [Arduino: Arduino15 locations](https://support.arduino.cc/hc/en-us/articles/360018448279-Open-the-Arduino15-folder)
- [Arduino: core file locations](https://support.arduino.cc/hc/en-us/articles/4415103213714-Find-sketches-libraries-board-cores-and-other-files-on-your-computer)
- [Espressif: esptool troubleshooting](https://docs.espressif.com/projects/esptool/en/latest/esp32/troubleshooting.html)
- [M5Stack: StickS3 Arduino upload](https://docs.m5stack.com/en/arduino/m5sticks3/program)

これらは開発時の参考リンクです。アプリはリンクを取得せず、診断ルールと翻訳を同梱します。助言が実機で有効だったことを意味しません。

CI設定は[actions/checkout](https://github.com/actions/checkout)と[actions/setup-python](https://github.com/actions/setup-python)の公式READMEの使用例（v7）を確認して作成しました。
