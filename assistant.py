from google import genai
from google.genai import types

MODEL = "gemini-4-hydrogen"  # use the model name that worked in test_ai.py


class Assistant:
    def __init__(self, memory):
        self.memory = memory
        self.client = genai.Client()  # reads GEMINI_API_KEY
        self.history = []             # recent chat, lost on exit

    def reply(self, question):
        facts = "\n".join(f"- {fact}" for fact in self.memory.facts)
        instructions = (
            "You are MiniMe, Ayush's personal assistant. Keep answers short.\n"
            f"Facts he asked you to remember:\n{facts}"
        )
        chat = "\n".join(self.history[-10:])

        response = self.client.models.generate_content(
            model=MODEL,
            contents=f"{chat}\nAyush: {question}\nMiniMe:",
            config=types.GenerateContentConfig(system_instruction=instructions),
        )

        self.history.append(f"Ayush: {question}")
        self.history.append(f"MiniMe: {response.text}")
        return response.text