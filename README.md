# 🎤 音声アシスタント

Web Speech APIとGoogle Gemini APIを使用した日本語対応の音声アシスタントです。

## 機能

- ✅ **音声認識**: Web Speech APIによる日本語音声認識
- ✅ **AI応答**: Google Gemini 2.5 Flashによる自然な会話
- ✅ **音声合成**: Web Speech APIによる日本語音声読み上げ
- ✅ **会話履歴**: セッション内でコンテキストを保持
- ✅ **リアルタイム**: ストリーミング応答で即座に反応
- ✅ **完全無料**: すべて無料のAPIとブラウザ機能を使用

## 技術スタック

### バックエンド
- **FastAPI**: Python製の高速APIフレームワーク
- **Google Gemini API**: Gemini 2.5 Flashによる応答生成（無料）

### フロントエンド
- **React 18**: UIライブラリ
- **Vite**: 高速ビルドツール
- **TailwindCSS**: ユーティリティファーストCSSフレームワーク
- **Web Speech API**: ブラウザ標準の音声認識・合成API

## セットアップ

### 前提条件

- Python 3.9以上
- Node.js 18以上
- Google APIキー（Gemini API）
- **対応ブラウザ**: Chrome、Edge、Safari（音声認識対応）

### 1. Google APIキーの取得

1. [Google AI Studio](https://aistudio.google.com/app/apikey)にアクセス
2. Googleアカウントでログイン
3. "Create API Key"をクリック
4. キーをコピー（後で使用）

### 2. バックエンドのセットアップ

```powershell
# プロジェクトディレクトリに移動
cd C:\Users\yamas\CascadeProjects\voice-assistant\backend

# 仮想環境を作成
python -m venv venv

# 仮想環境を有効化
.\venv\Scripts\Activate.ps1

# 依存関係をインストール
pip install -r requirements.txt

# 環境変数ファイルを作成
copy .env.example .env

# .envファイルを編集してAPIキーを設定
# GOOGLE_API_KEY=your_actual_api_key_here
notepad .env
```

### 3. バックエンドの起動

```powershell
# FastAPIサーバーを起動
python main.py
```

サーバーは http://localhost:8000 で起動します。

### 4. フロントエンドのセットアップ

新しいターミナルを開いて：

```powershell
# フロントエンドディレクトリに移動
cd C:\Users\yamas\CascadeProjects\voice-assistant\frontend

# 依存関係をインストール
npm install

# 開発サーバーを起動
npm run dev
```

フロントエンドは http://localhost:5173 で起動します。

### 5. ブラウザでアクセス

http://localhost:5173 をブラウザで開いて音声アシスタントを使用できます。

## 使い方

### 基本操作

1. **マイクボタンをクリック**: 音声認識開始
2. **話す**: 質問や会話を話す
3. **自動認識**: 話し終わると自動的に認識完了
4. **AI応答**: Gemini APIが応答を生成
5. **音声読み上げ**: 自動的に音声で返答

### 機能

- **🎤 音声入力**: マイクボタンで音声認識開始/停止
- **🔇 ミュート**: 右上のスピーカーアイコンで音声読み上げON/OFF
- **💬 会話履歴**: 画面に会話履歴が表示され、コンテキストを保持
- **⚡ リアルタイム**: ストリーミングで即座に応答

### 会話例

- 「こんにちは」
- 「今日の天気は？」
- 「Pythonについて教えて」
- 「おすすめの本は？」
- 「前の質問について詳しく教えて」（会話履歴を参照）

## プロジェクト構造

```
voice-assistant/
├── backend/
│   ├── main.py              # FastAPI メインアプリケーション
│   ├── requirements.txt     # Python依存関係
│   └── .env.example         # 環境変数テンプレート
├── frontend/
│   ├── src/
│   │   ├── App.jsx          # メインReactコンポーネント
│   │   ├── main.jsx         # エントリーポイント
│   │   ├── index.css        # グローバルスタイル
│   │   └── lib/
│   │       └── utils.js     # ユーティリティ関数
│   ├── package.json         # Node.js依存関係
│   ├── vite.config.js       # Vite設定
│   ├── tailwind.config.js   # TailwindCSS設定
│   └── index.html           # HTMLテンプレート
└── README.md                # このファイル
```

## トラブルシューティング

### 音声認識が動作しない

**原因**: ブラウザが音声認識に対応していない

**解決策**: 
- Chrome、Edge、Safariを使用してください
- HTTPSまたはlocalhostで実行してください（セキュリティ要件）

### マイクが認識されない

**原因**: マイクの許可が必要

**解決策**: 
1. ブラウザのアドレスバーのマイクアイコンをクリック
2. 「許可」を選択
3. ページをリロード

### 音声が読み上げられない

**原因**: ミュートになっている、またはブラウザの音声合成が無効

**解決策**: 
1. 右上のスピーカーアイコンを確認（ミュート解除）
2. ブラウザの音量を確認
3. システムの音量を確認

### Gemini APIエラー

**エラー**: `400 API key not valid`

**解決策**: 
1. `.env` ファイルのAPIキーが正しいか確認
2. [Google AI Studio](https://aistudio.google.com/app/apikey)でAPIキーが有効か確認

## コスト管理

### 完全無料

このプロジェクトは**完全無料**で使用できます：

- **Web Speech API**: ブラウザ標準機能（無料）
- **Gemini 2.5 Flash**: 無料枠
  - 月100万トークン（入力）
  - 日1,500リクエスト
  - クレジットカード不要

### 制限

- **音声認識**: ブラウザ依存、ネットワーク接続必要
- **音声合成**: ブラウザ依存、声質の選択肢が限定的
- **Gemini API**: 無料枠の制限内で使用

## カスタマイズ

### システムプロンプトの変更

`backend/main.py` の `generate_stream` 関数内のシステムプロンプトを編集：

```python
system_prompt = """あなたのカスタムプロンプト"""
```

### 音声の設定

`frontend/src/App.jsx` の `speak` 関数で調整：

```javascript
utterance.rate = 1.0  // 速度（0.1〜10）
utterance.pitch = 1.0 // 音程（0〜2）
utterance.volume = 1.0 // 音量（0〜1）
```

### UIのカスタマイズ

`frontend/tailwind.config.js` でカラーテーマを変更可能。

## 今後の拡張案

- [ ] ウェイクワード機能（「OK アシスタント」で起動）
- [ ] 音声コマンド（タイマー、リマインダーなど）
- [ ] 多言語対応（英語、中国語など）
- [ ] 音声の声質選択
- [ ] 会話履歴の永続化
- [ ] デスクトップアプリ化（Electron）
- [ ] モバイルアプリ化（React Native）

## ライセンス

MIT License

## サポート

問題が発生した場合は、以下を確認してください：

1. Python、Node.jsのバージョン
2. `.env` ファイルの設定
3. ブラウザの対応状況（Chrome、Edge、Safari推奨）
4. マイクの許可設定

---

**作成日**: 2025-10-04
**バージョン**: 1.0.0
