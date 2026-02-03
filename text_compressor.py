import requests
import json
import os
from dotenv import load_dotenv


load_dotenv()

API_KEY = os.getenv('GEMINI_API_KEY')
API_URL = f"https://generativelanguage.googleapis.com/v1/models/gemini-2.5-flash:generateContent?key={API_KEY}"


def count_characters (text):
    """count the correct characters"""
    cleaned_text = text.replace(' ', '').replace('\n', '').replace('\r', '').replace('\t', '')
    return len(cleaned_text)

def compress_text(text, max_length, condition):
    """AIを使って文章を圧縮する"""
    
    prompt = f"""以下の文章を、伝えたい内容や情報を一切削ぎ落とさずに、{max_length}文字{condition}に圧縮してください。

【重要なルール】
- 元の文章が伝えている情報や意図をすべて保持すること
- より簡潔な表現、言い換え、構造の最適化で文字数を削減すること
- 内容を省略したり要約したりしないこと
- 文体(ですます調やである調など)は元の文章の形式を保持すること
- 圧縮後の文章のみを出力し、説明文は一切含めないこと

元の文章（{len(text)}文字）:
{text}"""
    
    headers = {
        "Content-Type": "application/json",
    }
    
    data = {
        "contents" : [
            {
                "parts" : [
                    {"text" : prompt}
                ]
            }
        ]
    }
    
    try:
        response = requests.post(API_URL, headers=headers, json=data)
        response.raise_for_status()
        
        result = response.json()
        return result["candidates"][0]["content"]["parts"][0]["text"].strip()
    
    except requests.exceptions.RequestException as e:
        print(f"APIエラーが発生しました: {e}")
        return None

def main():
    print("=== 文章圧縮ツール ===\n")
    
    # 元の文章を入力
    print("圧縮したい文章を入力してください（入力終了は空行でEnter）:")
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
    
    original_text = "\n".join(lines).strip()
    
    if not original_text:
        print("文章が入力されていません。")
        return
    
    print(f"\n元の文字数: {len(original_text)}文字\n")
    
    # 目標文字数を入力
    print("目標文字数を入力してください")
    target_length = int(input())
    
    # 以下/未満を選択
    print(f"{target_length}以下なら1、{target_length}未満なら0を入力してください。")
    inclusive_flag = int(input())
    
    condition = "以下" if inclusive_flag == 1 else "未満"
    max_length = target_length if inclusive_flag == 1 else target_length - 1
    
    print("\n修正しています...\n")
    
    # 圧縮実行
    compressed_text = compress_text(original_text, max_length, condition)
    
    if compressed_text:

        actual_length = count_characters(compressed_text)

        print(f"出力[{compressed_text}]")
        print(f"\n圧縮後の文字数: {len(compressed_text)}文字")
        
        # 目標達成確認
        within_limit = (len(compressed_text) <= target_length) if inclusive_flag == 1 else (len(compressed_text) < target_length)
        
        if within_limit:
            print("✓ 目標文字数を達成しました！")
        else:
            print("✗ 目標文字数を超えています。再度圧縮が必要です。")
    else:
        print("圧縮に失敗しました。")

if __name__ == "__main__":
    main()