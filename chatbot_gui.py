import tkinter as tk
from tkinter import scrolledtext
import random

# ==========================================================
# 既存のチャットボットロジック（そのまま流用）
# ==========================================================

RESPONSE_PATTERNS = {
    # 挨拶と終了
    ("こんにちは", "やあ", "ども"): ["こんにちは！何かお困りですか？", "やあ、元気？"],
    ("ありがとう", "感謝"): ["どういたしまして。", "お役に立てて嬉しいです！"],
    ("さようなら", "またね", "おしまい"): ["さようなら。良い一日を！", "またいつでも話しかけてね👋"],
    
    # 趣味・興味
    ("python", "プログラミング"): ["Pythonはとても強力な言語ですね！どんなプロジェクトに興味がありますか？", "プログラミングは楽しいですよね。"],
    ("天気", "寒い", "暑い"): ["今の天気は分かりませんが、体調に気をつけてください。", "天気の話題は和みますね😊"],
    
    # ユーティリティ
    ("時間", "いま何時"): ["残念ながら、正確な現在時刻は確認できません。", "時間は大切ですよね。"],
    ("名前", "誰"): ["私はシンプルなチャットボットです。", "私の開発者はあなたと同じPythonを学んでいる人かもしれません。"],

    # リセット機能のキーワードと応答
    ("リセット", "最初から", "やり直し"): ["かしこまりました。会話を最初から始めますね。", "リセットします。何からお話ししましょうか？"],
    
    # デフォルトの応答
    "DEFAULT": ["ごめんなさい、よく分かりません。", "もう少し詳しく教えてください。", "それは興味深いですね。"]
}

def get_response(user_input: str) -> str:
    """ユーザーの入力からキーワードを抽出し、応答を返す関数"""
    processed_input = user_input.lower()
    
    for patterns, responses in RESPONSE_PATTERNS.items():
        if isinstance(patterns, tuple):
            for keyword in patterns:
                if keyword in processed_input:
                    return random.choice(responses)

    return random.choice(RESPONSE_PATTERNS["DEFAULT"])

# ==========================================================
# TkinterによるGUIの実装
# ==========================================================

class ChatApp:
    def __init__(self, master):
        self.master = master
        master.title("Python シンプルチャットボット")

        # 1. 会話履歴表示エリア (Textウィジェット)
        self.chat_history = scrolledtext.ScrolledText(master, wrap=tk.WORD, state='disabled', width=50, height=20, font=('Helvetica', 10))
        self.chat_history.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

        # 2. 入力エリア (Entryウィジェット)
        self.user_input = tk.Entry(master, width=40, font=('Helvetica', 10))
        self.user_input.grid(row=1, column=0, padx=10, pady=10, sticky="ew")
        
        # Enterキーでも送信できるようにバインド
        self.user_input.bind("<Return>", self.send_message_event) 

        # 3. 送信ボタン (Buttonウィジェット)
        self.send_button = tk.Button(master, text="送信", command=self.send_message)
        self.send_button.grid(row=1, column=1, padx=10, pady=10)

        # 初期メッセージ
        self.append_to_chat("チャットボット: こんにちは！何からお話ししましょうか？")

    def append_to_chat(self, message):
        """会話履歴にメッセージを追加するヘルパー関数"""
        # Textウィジェットを一時的に編集可能にする
        self.chat_history.config(state='normal')
        
        # メッセージを追記
        self.chat_history.insert(tk.END, message + "\n\n")
        
        # 自動で一番下までスクロール
        self.chat_history.see(tk.END)
        
        # 再度編集不可に戻す
        self.chat_history.config(state='disabled')

    def send_message_event(self, event):
        """Enterキーイベント用。引数(event)を受け取る"""
        self.send_message()

    def send_message(self):
        """送信ボタンが押されたとき、またはEnterキーが押されたときの処理"""
        user_message = self.user_input.get()
        
        # 入力が空の場合は何もしない
        if not user_message:
            return

        # 1. ユーザーのメッセージを履歴に追加
        self.append_to_chat(f"あなた: {user_message}")

        # 2. 入力欄をクリア
        self.user_input.delete(0, tk.END)

        # 3. メッセージの処理（リセットと終了の確認）
        processed_input = user_message.lower()
        
        # リセット処理
        reset_patterns = ("リセット", "最初から", "やり直し")
        if any(word in processed_input for word in reset_patterns):
            response = random.choice(RESPONSE_PATTERNS[reset_patterns])
            self.append_to_chat(f"チャットボット: {response}")
            # リセットの場合、特に何もしなくても会話は続く（データが保持されていないため）
            return

        # 終了処理
        end_patterns = ("さようなら", "またね", "おしまい")
        if any(word in processed_input for word in end_patterns):
            response = get_response(user_message)
            self.append_to_chat(f"チャットボット: {response}")
            
            # 終了メッセージを出した後、入力とボタンを無効にする
            self.user_input.config(state='disabled')
            self.send_button.config(state='disabled')
            return

        # 4. 通常の応答を生成し、履歴に追加
        bot_response = get_response(user_message)
        self.append_to_chat(f"チャットボット: {bot_response}")


if __name__ == "__main__":
    # Tkinterのルートウィンドウを作成
    root = tk.Tk()
    
    # アプリケーションのインスタンスを作成
    app = ChatApp(root)
    
    # ウィンドウのサイズ変更を不可にする（レイアウト崩れを防ぐため）
    root.resizable(False, False)
    
    # GUIのメインループを開始
    root.mainloop()