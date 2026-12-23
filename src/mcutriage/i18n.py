"""Bundled translations; no network service or locale files are required."""

MESSAGES: dict[str, tuple[str, str]] = {
    "app.title": ("MCUTriage — マイコンのトラブル診断", "MCUTriage — board troubleshooting"),
    "app.subtitle": (
        "USBの接続を確認し、IDEのエラーから次の手順を探す",
        "Check the USB connection and find next steps for an IDE error",
    ),
    "app.safety": (
        "読み取り専用・オフライン / ポートを開かず、機器や設定を変更しません。",
        "Read-only and offline / No ports are opened; devices and settings are not changed.",
    ),
    "app.validation": (
        "診断の限界：表示は観測結果または原因候補です。故障・ドライバー不足・解決効果を断定しません。",
        "Diagnosis limits: observations and possible causes do not establish a fault, a missing driver or the effectiveness of a fix.",
    ),
    "refresh": ("再確認", "Refresh"),
    "monitor": ("2秒ごとに接続を確認", "Check connections every 2 seconds"),
    "scanning": ("確認中…", "Checking…"),
    "updated": ("最終確認", "Last checked"),
    "scan.failed_short": ("ポートの取得に失敗", "Port scan failed"),
    "devices": ("USB・シリアル", "USB / serial"),
    "environment": ("開発環境", "Environment"),
    "diagnosis": ("診断・次の手順", "Diagnosis / next steps"),
    "history": ("接続履歴（直近100件）", "Connection history (latest 100)"),
    "port": ("ポート", "Port"),
    "description": ("説明", "Description"),
    "usb": ("USB識別子 VID:PID", "USB identifier VID:PID"),
    "serial_number": ("シリアル番号", "Serial number"),
    "manufacturer": ("メーカー", "Manufacturer"),
    "product": ("製品名", "Product"),
    "location": ("USB接続位置", "USB location"),
    "device.details": (
        "一覧からデバイスを選ぶと詳細を表示します。型番はUSB情報だけでは不明です。",
        "Select a device for details. USB metadata alone does not establish the board model.",
    ),
    "device.scope": (
        "USB属性を確認できないポートも表示します。全USB機器の一覧ではありません。",
        "Ports without USB metadata are also shown. This is not a list of all USB devices.",
    ),
    "log.label": (
        "IDEのエラーをここに貼り付け（任意・最大100,000文字）",
        "Paste an IDE error here (optional, up to 100,000 characters)",
    ),
    "analyze": ("エラーを診断", "Analyze error"),
    "log.changed": (
        "入力が変更されました。再診断できます。",
        "Input changed. Run Analyze to update.",
    ),
    "clear": ("ログを消去", "Clear log"),
    "preview": ("レポートを確認・編集", "Review / edit report"),
    "preview.notice": (
        "生ログ・機器固有番号・実際のファイルパス・日時を省いた下書きです。追記した内容も含め、共有前に確認してください。",
        "This draft omits raw logs, unique device IDs, actual file paths and timestamps. Review it, including anything you add, before sharing.",
    ),
    "save": ("編集した内容を保存…", "Save edited text…"),
    "close": ("閉じる", "Close"),
    "saved": ("レポートを保存しました。", "Report saved."),
    "save.failed": (
        "保存できませんでした。保存先の権限や空き容量を確認してください。",
        "Could not save. Check destination permissions and free space.",
    ),
    "error": ("エラー", "Error"),
    "log.too_large": (
        "ログが長すぎます。関連するエラーの前後を100,000文字以内にしてください。",
        "The log is too long. Keep the relevant error and context within 100,000 characters.",
    ),
    "unknown": ("不明", "Unknown"),
    "found": ("確認できた", "Detected"),
    "not_detected": ("確認範囲では未検出", "Not detected in checked locations"),
    "observed": ("観測結果", "Observed"),
    "possible": ("原因候補", "Possible cause"),
    "evidence": ("根拠", "Evidence"),
    "cause": ("考えられる理由", "Explanation"),
    "steps": ("次に試すこと", "Next checks"),
    "connected": ("接続を検知", "Connection detected"),
    "disconnected": ("切断を検知", "Disconnection detected"),
    "history.empty": (
        "まだ変化はありません。起動時の一覧は接続イベントに数えません。",
        "No changes yet. Initial inventory is not counted as a connection event.",
    ),
    "env.scope": (
        "標準配置・PATHのみの確認です。正常動作やカスタム配置は判定しません。",
        "Only standard locations and PATH are checked; working builds and custom locations are not verified.",
    ),
    "env.scanning": ("開発環境を確認中…", "Checking the development environment…"),
    "env.runtime": (
        "このアプリを実行しているPython環境の情報です。",
        "Information about the Python environment running this app.",
    ),
    "env.path": (
        "PATHにある実行ファイルの場所だけを確認。バージョン・動作は不明です。",
        "Executable location on PATH only. Version and functionality are unknown.",
    ),
    "env.ide": (
        "/Applications と ~/Applications のArduinoアプリを確認。別の配置は不明です。",
        "Arduino apps under /Applications and ~/Applications only; other locations are unknown.",
    ),
    "env.cores": (
        "~/Library/Arduino15/packages のplatform.txtの存在を確認。カスタム配置・ビルド可否は不明です。",
        "Checks for platform.txt in ~/Library/Arduino15/packages. Custom locations and build success are unknown.",
    ),
    "env.failed": ("読み取りに失敗しました。状態は不明です。", "Reading failed. State is unknown."),
    "env.unsupported": (
        "このOSのIDE・コアの検査は未対応です。macOSを優先して開発しています。",
        "IDE/core inspection is not implemented for this OS. macOS is the first target.",
    ),
    "ports.dependency": (
        "pyserialを読み込めず、ポート一覧は不明です。READMEの環境準備を確認してください。",
        "pyserial could not be imported. Ports are unknown. See the README setup instructions.",
    ),
    "ports.failed": (
        "ポート情報の取得に失敗しました。接続状態は不明です。再確認してください。",
        "Port enumeration failed. Connection state is unknown. Try Refresh.",
    ),
    "report.title": ("MCUTriage 診断レポート", "MCUTriage diagnostic report"),
    "report.privacy": (
        "生ログ・機器固有番号・実際のファイルパス・日時を省いた下書きです。追記を含めて共有前に確認してください。",
        "This draft omits raw logs, unique device IDs, actual file paths and timestamps. Review additions and the full draft before sharing.",
    ),
    "report.history": ("接続履歴（古い順）", "Connection history (oldest first)"),
    "report.os": ("OS", "OS"),
    "report.empty": ("検出されたポートはありません。", "No ports were detected."),
    "report.model": (
        "ボード型番・通信可否・実機での解決効果：不明／未検証",
        "Board model, communication and effectiveness on hardware: unknown / unverified",
    ),
    "ports.present.title": (
        "USB属性を持つシリアルポートを確認",
        "Serial ports with USB metadata detected",
    ),
    "ports.present.cause": (
        "OSからポート情報を取得できました。書き込みや通信の成功を意味しません。",
        "The OS returned port metadata. This does not prove successful uploads or communication.",
    ),
    "ports.present.steps": (
        "IDEのポート選択と、この一覧のポートを比較してください。\n型番は基板の表示・購入情報・メーカー資料で確認してください。",
        "Compare the IDE's selected port with this list.\nConfirm the model from the board label, purchase information or manufacturer documentation.",
    ),
    "ports.none.title": ("シリアルポートが見つかりません", "No serial ports detected"),
    "ports.none.cause": (
        "未接続、ケーブル、ハブ、OS側の認識、USBモードなど複数の可能性があります。原因は不明です。",
        "Possible reasons include no connection, cable, hub, OS recognition or USB mode. The cause is unknown.",
    ),
    "ports.none.steps": (
        "データ通信対応と分かっているUSBケーブルで、PCに直接つなぎ直してください。\n別のUSBポートを試し、一覧の変化を確認してください。\n基板の正確な型番とメーカーの接続手順を確認してください。",
        "Reconnect directly to the computer with a known data-capable USB cable.\nTry another USB port and watch for changes.\nCheck the exact board model and its manufacturer's connection instructions.",
    ),
    "ports.unconfirmed.title": ("USB接続かどうかは不明です", "USB connection is unknown"),
    "ports.unconfirmed.cause": (
        "ポートはありますがUSB属性を取得できません。Bluetoothなどのポートの場合も、USB情報が不足している場合もあります。",
        "Ports exist without USB metadata. They may be Bluetooth ports or USB ports with incomplete information.",
    ),
    "ports.unconfirmed.steps": (
        "対象の基板を抜き差ししたときに変わるポートを確認してください。\n基板が一覧にない場合は、データ通信対応ケーブルと直結を試してください。",
        "Look for a port that changes when you reconnect the board.\nIf it does not appear, try a data-capable cable and a direct connection.",
    ),
    "ports.error.title": ("接続状態は不明です", "Connection state is unknown"),
    "ports.error.cause": (
        "ポート一覧の取得が完了していません。切断や故障とは判定できません。",
        "Port enumeration did not complete. This is not evidence of disconnection or damage.",
    ),
    "ports.error.steps": (
        "再確認ボタンを押してください。\npyserialとPythonの準備手順をREADMEで確認してください。",
        "Press Refresh.\nCheck the pyserial and Python setup in the README.",
    ),
    "log.empty.title": ("エラーログは未入力です", "No error log supplied"),
    "log.empty.cause": (
        "エラーの原因はまだ判定できません。",
        "The error cause cannot be assessed yet.",
    ),
    "log.empty.steps": (
        "IDEに表示されたエラーと、その直前の数行を貼り付けて「エラーを診断」を押してください。",
        "Paste the IDE error with a few preceding lines, then select Analyze error.",
    ),
    "log.unknown.title": ("このログの原因は不明です", "This log's cause is unknown"),
    "log.unknown.cause": (
        "同梱の分類ルールに一致しませんでした。問題がないとは判定していません。",
        "No bundled classification rule matched. This does not mean there is no problem.",
    ),
    "log.unknown.steps": (
        "IDEの出力を上にたどり、最初の具体的なエラーと前後の数行を貼り付けてください。\nソースのビルド中、ポートを開くとき、書き込み中のどこで止まったかを確認してください。",
        "Scroll back in the IDE output and paste the first specific error with a few lines around it.\nCheck where the process stopped: building, opening the serial port or uploading.",
    ),
}

# Each rule has its own explanation and actionable, non-automatic checks.
RULE_TEXT = {
    "port_open_uncertain": (
        ("ポートを開けない原因は未確定", "The port could not be opened"),
        (
            "ログは使用中とポート不在の両方を候補に挙げています。直後に個別のエラーがあれば、そちらも確認してください。",
            "The log lists both a busy port and a missing port as possibilities. Look for a specific error immediately below it.",
        ),
        (
            "まず再確認を押し、対象ポートがまだ一覧にあるか確認してください。\n一覧にある場合は、IDEのシリアルモニターなど同じポートを使うアプリを確認してください。",
            "Refresh and check whether the intended port is still in the list.\nIf it is present, check the IDE serial monitor and other apps that may be using it.",
        ),
    ),
    "port_unselected": (
        ("書き込み先のポートが未指定", "No upload port selected"),
        (
            "IDEに書き込み先が渡されていません。未接続や故障かどうかは、このログでは分かりません。",
            "The uploader did not receive a port selection. This log does not establish whether the board is connected or working.",
        ),
        (
            "USB・シリアル一覧で、基板の接続時に増えるポートを確認してください。\nArduino IDEでボードとポートを選んでください。",
            "Check which entry appears in USB / serial when the board is connected.\nSelect the board and port in Arduino IDE.",
        ),
    ),
    "com_state": (
        ("WindowsでCOMポートを設定できない候補", "Possible Windows COM configuration issue"),
        (
            "avrdudeがCOMポートを設定できなかったというログです。一部のCH340搭載ボードで報告されていますが、チップやドライバーの種類は未確認です。",
            "avrdude could not configure a COM port. This is documented for some CH340-based boards; the chip and driver are unconfirmed.",
        ),
        (
            "デバイスマネージャーの「ポート」で対象のCOM番号と機器名を確認してください。\nCH340かを確認できた場合は、Arduino公式の「can't set com-state」の案内を参照してください。",
            "Check the matching COM number and device name under Ports in Device Manager.\nIf you confirm CH340 hardware, consult Arduino's official can't set com-state guide.",
        ),
    ),
    "esp_boot": (
        ("ESP系の書き込み用起動モードが違う候補", "Possible ESP download-mode mismatch"),
        (
            "書き込みツールはチップの起動状態を読み取れましたが、書き込み受付用の状態ではありませんでした。",
            "The uploader read the chip's startup state but did not find the expected download mode.",
        ),
        (
            "基板の型番を確認し、メーカーのダウンロードモード手順を参照してください。\nStickS3の場合はM5Stack公式のStickS3書き込み手順を参照し、起動モード切り替え後にIDEでポートを確認してください。",
            "Confirm the board model and follow its manufacturer's download-mode instructions.\nFor StickS3, use M5Stack's StickS3 upload guide and recheck the IDE port after changing boot mode.",
        ),
    ),
    "esp_chip": (
        ("ESP系チップとボード設定が違う候補", "Possible ESP chip configuration mismatch"),
        (
            "ログでは検出したESPチップと指定したチップが一致していません。別の基板のポートを選んだ場合にも起こり得ます。",
            "The log reports a mismatch between the detected and requested ESP chip. Selecting another board's port could also cause it.",
        ),
        (
            "基板の型番を確認し、IDEのボード設定を選び直してください。\n複数の基板がある場合は、対象のポートを確認してください。",
            "Confirm the board model and reselect the IDE board setting.\nIf multiple boards are attached, check which port belongs to the intended board.",
        ),
    ),
    "serial_io": (
        ("シリアル通信を続けられない候補", "Possible serial I/O failure"),
        (
            "書き込みツールのシリアル処理で例外が出ています。再接続でポートが変わった場合や、通信が途中で途切れた場合があります。",
            "The uploader reported a serial exception. The port may have changed or communication may have been interrupted.",
        ),
        (
            "再確認を押し、IDEで現在のポートを選び直してください。\n書き込みが終了してから、データ対応ケーブルでPCに直接つないで再現するかを確認してください。",
            "Refresh the port list and select the current port in your IDE.\nAfter the upload has ended, check whether a direct connection with a data-capable cable reproduces the problem.",
        ),
    ),
    "m5_library": (
        ("M5UnifiedまたはM5GFXのヘッダーが見つからない", "M5Unified or M5GFX header missing"),
        (
            "ヘッダーはライブラリの機能を使うためのファイルです。ビルド中に見つからないため、基板への書き込みより前で止まっています。",
            "A header lets the sketch use library features. The build could not find it, so it stopped before the upload.",
        ),
        (
            "Arduino IDEのライブラリマネージャーでログに出た名前を確認してください。\nStickS3なら、公式手順にあるM5Unified・M5GFXと依存ライブラリ、ボード名M5StickS3を照合してください。",
            "Check the name from the log in Arduino IDE Library Manager.\nFor StickS3, compare M5Unified, M5GFX, their dependencies and the M5StickS3 board selection with the official guide.",
        ),
    ),
    "sketch_size": (
        ("プログラムのサイズが上限を超えた候補", "Possible program size limit"),
        (
            "選んだボード設定で、できあがったプログラムが保存領域に収まらないというエラーです。",
            "The built program exceeds the storage limit for the selected board configuration.",
        ),
        (
            "まず実物とIDEのボード選択が一致するか確認してください。\nビルド出力の使用量と上限を比べ、不要な画像やライブラリを減らせるか確認してください。",
            "First check that your IDE board selection matches the hardware.\nCompare usage with the limit in the build output and check for unused assets or libraries.",
        ),
    ),
    "busy": (
        ("ポートが使用中の可能性", "The port may be busy"),
        (
            "ログにポートの使用中を示す表現があります。別のシリアルモニターやアプリが使用している可能性があります。所有プロセスは未確認です。",
            "The log reports a busy port. Another serial monitor or app may be using it. The owning process has not been checked.",
        ),
        (
            "Arduino IDEのシリアルモニターと、同じ基板を使う他のアプリを自分で閉じてください。\nIDEのポートを選び直して、書き込みを再試行してください。",
            "Close the IDE serial monitor and other apps using this board yourself.\nReselect the port in your IDE and retry the upload.",
        ),
    ),
    "permission": (
        ("アクセスが拒否された可能性", "Possible access denial"),
        (
            "ポートやファイルへのアクセス拒否がログにあります。権限不足や他アプリの使用などが候補ですが、対象と原因は周辺のログで確認が必要です。",
            "The log reports denied access to a port or file. Permissions or another app may be involved; check the surrounding log for the target and cause.",
        ),
        (
            "拒否された対象がシリアルポートなら、同じポートを使う他のアプリを閉じ、接続し直してください。\nファイルの場合は、示された保存先を確認してください。\nOSとメーカーの案内を確認してから、権限変更などを検討してください。",
            "If the target is a serial port, close other apps using it and reconnect.\nIf it is a file, check the indicated destination.\nCheck OS and manufacturer guidance before considering permission changes.",
        ),
    ),
    "port_missing": (
        ("選択したポートが存在しない可能性", "The selected port may no longer exist"),
        (
            "ログはシリアルポートを見つけられなかったことを示しています。再接続や起動モードの変化でポート名が変わる場合があります。",
            "The log reports a missing serial port. Reconnection or a boot-mode change can change its name.",
        ),
        (
            "一覧を更新し、現在存在するポートをIDEで選び直してください。\n対象基板を抜き差しして、変化するポートを確認してください。",
            "Refresh and select a currently listed port in the IDE.\nReconnect the board and identify which port changes.",
        ),
    ),
    "esp_connect": (
        ("ESP系の接続・起動モードの問題候補", "Possible ESP connection or boot-mode issue"),
        (
            "書き込みツールが期待した応答を受け取れていません。ポート、ケーブル、電源、起動モードなどが候補で、原因は未確定です。",
            "The uploader did not receive the expected response. Port, cable, power and boot mode are possible causes; none is confirmed.",
        ),
        (
            "基板の型番と選択したボード・ポートを確認してください。\nデータ通信対応ケーブルで直接接続してください。\nBOOT/RESET操作は型番ごとに異なります。メーカーの手順を確認してから操作してください。",
            "Check the board model and selected board/port.\nUse a data-capable cable and a direct connection.\nBOOT/RESET procedures vary by model; follow the manufacturer's instructions.",
        ),
    ),
    "avr_sync": (
        ("AVR系の書き込み応答エラー", "AVR upload synchronization error"),
        (
            "書き込み時の応答が期待と異なっています。ボード・プロセッサ選択、ケーブル、通信への干渉などが候補です。故障やブートローダー破損とは断定できません。",
            "The upload response was unexpected. Board/processor selection, cable or interference are possible causes. Damage or a corrupt bootloader is not established.",
        ),
        (
            "IDEのボード・プロセッサ・ポートを実物と照合してください。\n配線を変更する場合は先に電源を切り、RX/TX端子の接続が書き込みに影響していないか確認してください。",
            "Compare the IDE board, processor and port with the actual board.\nBefore changing wiring, disconnect power; check whether RX/TX connections interfere with uploading.",
        ),
    ),
    "missing_library": (
        ("ヘッダーファイル・ライブラリ不足の候補", "Possible missing header or library"),
        (
            "コンパイラがヘッダーを見つけられていません。USB接続ではなく、ライブラリや対象ボードの設定に関係する可能性があります。",
            "The compiler cannot find a header. The library or target-board setup may be involved.",
        ),
        (
            "fatal errorの直後のファイル名を確認してください。\nスケッチが指定するライブラリとボードを確認し、IDEでインストール状況を調べてください。",
            "Check the filename immediately after fatal error.\nCheck the sketch's required libraries and board, then inspect their installation in the IDE.",
        ),
    ),
    "board_config": (
        ("ボード設定・コアが見つからない候補", "Possible missing board configuration or core"),
        (
            "FQBN（ボードを指定する識別名）やボード用パッケージに関するエラーです。選択やインストール状況の確認が必要です。",
            "The error concerns the FQBN (the board configuration identifier) or a board package. Selection and installation need checking.",
        ),
        (
            "IDEで正確なボード型番を選び直してください。\nボードマネージャーで、そのボードを提供するパッケージの導入状況を確認してください。",
            "Select the exact board model in the IDE.\nCheck the relevant package in Boards Manager.",
        ),
    ),
    "compile": (
        ("コンパイル・リンクのエラー候補", "Possible compilation or linker error"),
        (
            "コードを実行用プログラムに変換する段階のエラーです。具体的な原因はログの詳細によって異なります。",
            "The error occurred while turning source code into a program. The specific cause depends on the detailed log.",
        ),
        (
            "ログ中の最初のerror:と、ファイル名・行番号を確認してください。\nサンプルとライブラリの対応版・ボード選択を確認してください。",
            "Check the first error: and its source filename/line number.\nCheck compatible sample/library versions and board selection.",
        ),
    ),
    "generic": (
        ("終了コードだけでは原因は不明です", "An exit code alone does not identify the cause"),
        (
            "exit statusやアップロード失敗は処理が失敗したという要約です。原因を特定する情報が足りません。",
            "An exit status or upload-failed summary only indicates failure. More specific information is needed.",
        ),
        (
            "終了メッセージより前にある具体的なエラーを含めて、再度貼り付けてください。",
            "Paste the specific error lines preceding the final failure summary.",
        ),
    ),
}
for _code, _parts in RULE_TEXT.items():
    for _suffix, _pair in zip(("title", "cause", "steps"), _parts):
        MESSAGES[f"log.{_code}.{_suffix}"] = _pair


def tr(key: str, language: str = "ja") -> str:
    if language not in ("ja", "en"):
        raise ValueError("Unsupported language")
    return MESSAGES[key][0 if language == "ja" else 1]
