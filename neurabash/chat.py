import os
from neurabash.online_client import OnlineClient
from neurabash.offline_client import OfflineClient
from neurabash.config import load_api_key
from neurabash.utils import analyze_repo, explain_file

class TerminalChat:
    def __init__(self):
        self.history = []
        self.mode = None

    def start(self):
        self.mode = input("Mode (online/offline): ").strip().lower()
        if self.mode == "online":
            key = load_api_key()
            self.client = OnlineClient(key)
        elif self.mode == "offline":
            self.client = OfflineClient()
        else:
            print("Invalid mode. Use 'online' or 'offline'.")
            return

        print("\n🧠 TerminalGPT Dev Assistant — type '/help' for commands\n")

        while True:
            user_input = input("You: ").strip()
            if not user_input:
                continue

            if user_input.lower() == "exit":
                print("👋 Bye, developer (cheater)!")
                break

            if user_input.lower() == "/help":
                print("\nCommands:\n  /history  View chat history\n  /clear    Clear history\n  /analyze <path>  Analyze repo\n  /explain <file>  Explain code file\n")
                continue

            if user_input.lower() == "/history":
                for msg in self.history:
                    print(f"{msg['role'].capitalize()}: {msg['content']}")
                continue

            if user_input.lower() == "/clear":
                self.history = []
                print("History cleared.")
                continue

            if user_input.startswith("/analyze "):
                path = user_input.split("/analyze ", 1)[1]
                result = analyze_repo(path)
                print(result)
                continue

            if user_input.startswith("/explain "):
                path = user_input.split("/explain ", 1)[1]
                result = explain_file(path)
                print(result)
                continue

            # Normal chat
            response = self.client.chat(user_input)
            self.history.append({"role": "user", "content": user_input})
            self.history.append({"role": "assistant", "content": response})
            print(f"AI: {response}\n")
