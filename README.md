# README

## これは何？

<p>これは、制限文字数を超えてしまった文章の文字数を減らすためのツールです。</p>
Claudeを使用して作成されました。

## 特徴

- 元の意味を最大限に維持しつつ、長い文章を文字数制限に収まるよう短縮
- Gemini AI を活用
- ターミナル上で完全に動作

## 主な用途

- 奨学金の申請
- 文字数制限のあるフォームへの投稿
- 学術論文の抄録

## 必要条件

### Python バージョン

    - Python3.6 or higher
    - requests library
    - python-dotenv library

### API セットアップ

    1. Google AI Studio から無料の API キーを取得
    2. クレジットカードの登録は不要（現時点）
    3. 無料枠でも十分な利用制限が設定されています！

## インストール

#### **1. (推奨) 仮想環境の構築**

<p> 仮想環境を使用することで、プロジェクトの依存関係を隔離できます</p>

```bash
#create virtual environment
python -m venv venv

#Activate virtual environment
#On Windows:
venv\Scripts\activate
#On Mac/Linux
source venv/bin/activate

```

#### 2. 依存ライブラリのインストール

```bash
pip install requests python-dotenv
```

#### 3. .env ファイルの作成

```bash
GEMINI_API_KEY=your_api_key_here
```

※ 余分なスペースや記号は入れないでください。

#### 4. ディレクトリ構成

```bash
your-project/
├── .env
├── venv/
└── text_compressor.py
```

## 使い方

### 実行する

```bash
python text_compressor.py
```

#### 手順

1. 文章を入力

2. 目標文字数を入力

3. 制限タイプを選択

   1：N文字以下

   0：N文字未満

4. AIが処理

5. 結果を確認

## 実行例

```bash
=== 文章圧縮ツール ===

圧縮したい文章を入力してください（入力終了は空行でEnter）:
このプロジェクトは、長い文章を指定された文字数以内に圧縮するためのツールです。

元の文字数: 42文字

目標文字数を入力してください
30
30以下なら1、30未満なら0を入力してください。
1

修正しています...

出力[このツールは長文を指定文字数内に圧縮します。]
圧縮後の文字数: 25文字
✓ 目標文字数を達成しました！
```

## 仕組み

1. Gemini 2.5 Flash モデルを使用

2. 文章の意味・意図を解析

3. 以下を最適化：

   表現の簡潔化

   文構造の調整

   語彙の最適化

4. 情報を削らずに圧縮

5. 指定文字数内で出力

## 注意点

### 文字数カウント

- スペースも含めてカウント
- 出力結果の実際の文字数をチェック

## セキュリティ

### APIキーの管理

- `.env`は絶対にGithubに公開しない
- `.gitignore`に以下を追加する

```bash
.env
venv/
__pycache__/
*.pyc
```

- **APIキーは必ず秘密にしてください。**
