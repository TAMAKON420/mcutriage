# Reading an Arduino or ESP upload error / エラーの読み方

[日本語](#日本語) · [English](#english)

## 日本語

IDEの出力に `exit status 1` しか見えないときは、上へスクロールして、その前の具体的なエラーと前後数行を貼り付けます。MCUTriageの `L3` は貼り付けたテキストの3行目を指します。スケッチの行番号は、元のエラー中の `sketch.ino:12` などで確認できます。

| 止まった場所 | 探す手がかり | 最初に確認すること |
| --- | --- | --- |
| プログラムを作る（ビルド） | `Missing FQBN` | IDEで基板型番を選ぶ。FQBNはボード設定の識別名です。 |
| プログラムを作る（ビルド） | `M5Unified.h` や `M5GFX.h` が見つからない | ライブラリマネージャーでファイルを提供するライブラリと依存関係を確認。ボードマネージャーは基板用のビルド設定を管理する別の場所です。 |
| プログラムを作る（ビルド） | `Sketch too big` | 基板選択とビルド出力のサイズ上限を確認。使用量の表示だけは通常の出力です。 |
| 書き込み先を開く | `no upload port provided` | IDEのポートを選択。基板をつないだ際に増えたポートを探す。 |
| 書き込み先を開く | `Resource busy` やポートが見つからない | 一覧を更新。ポートがあればほかのシリアルモニター、なければ接続とポート名を確認。 |
| 基板とやり取りする | `Wrong boot mode detected` | 型番を確認し、メーカーの書き込み用起動モードを参照。StickS3と他機種では手順が異なります。 |
| 基板とやり取りする | `No serial data received` | 型番とポートを見直し、データ通信対応ケーブルで直結。原因を一つに特定できないログです。 |

原因候補が複数あるときは、失敗した操作に近い行から確認します。書き換えや配線変更の前に、ポートとボードの選択、データ対応ケーブル、メーカーのモデル別手順を確認すると切り分けやすくなります。StickS3では、Arduino IDEのボード名が `M5StickS3` であることを確認してください。

## English

If you only see `exit status 1`, scroll up in the IDE and paste the specific error with a few lines around it. `L3` in MCUTriage refers to line 3 of the pasted text. An original location such as `sketch.ino:12` refers to a line in your sketch.

| Stage | Clue | First check |
| --- | --- | --- |
| Building the program | `Missing FQBN` | Select the exact board in the IDE. FQBN is the identifier for its configuration. |
| Building the program | Missing `M5Unified.h` or `M5GFX.h` | Check the named library and its dependencies in Library Manager. Boards Manager supplies board configuration and build tools. |
| Building the program | `Sketch too big` | Check the board selection and the size limit reported by the build. A size summary on its own is normal. |
| Opening the port | `no upload port provided` | Select a port in the IDE. Look for the entry that appears when you attach the board. |
| Opening the port | `Resource busy` or a missing port | Refresh. If the port is listed, check for other serial monitors. If it is absent, check the connection and port name. |
| Talking to the board | `Wrong boot mode detected` | Confirm the exact model and consult its vendor's download-mode instructions. |
| Talking to the board | `No serial data received` | Check the model and port, and try a known data-capable cable connected directly. This message has several possible causes. |

Start with the log line closest to the failed operation. Check board and port selection and consult the model-specific guide before changing wiring or firmware. For StickS3, the Arduino IDE board selection is `M5StickS3`.

## Official references / 公式資料

- Arduino build, upload and memory errors. [Build errors](https://support.arduino.cc/hc/en-us/articles/4402764401554-If-your-sketch-doesn-t-compile) · [Upload errors](https://support.arduino.cc/hc/en-us/articles/4403365313810-If-your-sketch-doesn-t-upload) · [Size and memory](https://support.arduino.cc/hc/en-us/articles/4405339237522-The-console-prints-a-message-about-sketch-size-and-memory-usage)
- AVR synchronization, access and COM configuration. [avrdude errors](https://support.arduino.cc/hc/en-us/articles/4401874331410--Error-avrdude-when-uploading) · [CH340/COM-state case](https://support.arduino.cc/hc/en-us/articles/13148652511260-avrdude-ser-open-can-t-set-com-state-for-COMn)
- ESP boot, serial exceptions and chip selection. [Espressif esptool troubleshooting](https://docs.espressif.com/projects/esptool/en/latest/esp32/troubleshooting.html) · [Arduino-ESP32 Tools menu](https://docs.espressif.com/projects/arduino-esp32/en/latest/guides/tools_menu.html)
- StickS3 board selection and library dependencies. [M5Stack StickS3 upload guide](https://docs.m5stack.com/en/arduino/m5sticks3/program) · [M5Stack Library Manager](https://docs.m5stack.com/en/arduino/arduino_library)

検証範囲は[検証記録](VALIDATION.ja.md)に記載しています。See the validation record for the boundaries of hardware and log tests.
