# README

## What's this?

<p>This is a tool to reduce the number of characters in a sentence that exceeds the character limit.</p>
Created this with Claude.

## Features

- Shortens long sentences to fit within a character limit
- Keeps the original meaning as much as possible
- Powered by Gemini AI
- Works entirely in the terminal

## Use Case

- Scholarship application
- Form submissions with character limits
- Academic abstracts

## Requirements

### Python Version

    - Python3.6 or higher
    - requests library
    - python-dotenv library

### API Setup

    1. Get a free API key from Google AI Studio
    2. No credit card required(now)
    3. Free tier includes generous usage limits!

## Installation

#### **1. (Recommended) Set up virtual environment**

<p> Using a virtual environment keeps your project dependencies isolated</p>

```bash
#create virtual environment
python -m venv venv

#Activate virtual environment
#On Windows:
venv\Scripts\activate
#On Mac/Linux
source venv/bin/activate

```

#### **2. Install dependencies**

```bash
pip install requests python-dotenv
```

#### **3. Create `.env` file**

<p> Create a .env file in the same directory as the script:

```bash
GEMINI_API_KEY=your_api_key_here
```

**Note: DO NOT include any unnecessary spaces or symbols**

#### **4. Project structure**

```bash
   your-project/
   ├── .env
   ├── venv/
   └── text_compressor.py

```

## Usage

### Run the program

```bash

python text_compressor.py

```

### Follow the prompts

1. **Input your text:**
   Type or patste the text you want to reduce character (press Enter on an empty line to finish)
2. **Set target character count:**
   Enter the maximun number of characters
3. **Choose limit type:**
   - Enter `1` for "at most N characters"(≤ N)(N文字以下)
   - Enter `0` for "less than N characters"(< N)(N文字未満)
4. **Wait for compression:**
   The AI will process your text
5. **View results:**
   See the compressed text and character count

## Example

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

## How It Works

1. Uses Gemini 2.5 Flash AI model
2. AI analyzes the original text's meaning and intent
3. Rewrites the text using:
   - More concise expressions
   - Optimized sentence structure
   - Efficient wording
4. Ensures no information is lost
5. Returns text within your specified character limit

## Important Notes

### Character Counting

- Displays total character count including spaces
- Target limit is checked against the actual output length

## Security

### Protecting Your API Key

- NEVER commit `.env` file to version control
- Add to your `.gitignore`:

```bash
.env
venv/
__pycache__/
*.pyc
```

- **Keep your API key private**
