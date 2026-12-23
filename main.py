"""MiniMe in the terminal. Run with: python main.py"""

from assistant import Assistant
from memory import Memory

memory = Memory()
assistant = Assistant(memory)
print("MiniMe is ready. Type /exit to quit.")

while True:
    text = input("You: ").strip()

    if text == "/exit":
        break
    elif text.startswith("/remember "):
        memory.add(text[10:])  # everything after "/remember "
        print("MiniMe: Saved!")
    elif text.startswith("/forget "):
        num = text[8:].strip()
        if num.isdecimal() and memory.forget(int(num)):
            print("MiniMe: Deleted!")
        else:
            print("MiniMe: Invalid number")
    elif text == "/list":
        for i, fact in enumerate(memory.facts, 1):
            print(f"{i}. {fact}")
    elif text.startswith("/"):
        print("MiniMe: Unknown command")
    elif text:  # a normal message goes to the AI
        try:
            print("MiniMe:", assistant.reply(text))
        except Exception as e:
            print("MiniMe: Something went wrong:", e)