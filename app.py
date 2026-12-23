"""MiniMe web app. Run with: python -m streamlit run app.py"""

import os

import streamlit as st
from google import genai
from google.genai import types

from memory import Memory

MODEL = "gemini-4-hydrogen"
BACKUP = "gemini-3.5-flash-lite"  # used if the main model fails
HERE = os.path.dirname(os.path.abspath(__file__))

# Personality name -> instruction given to the model
VIBES = {
    "Chill buddy": "Talk like a relaxed, friendly buddy.",
    "Jarvis": "Talk like a calm, witty AI butler. Call him 'sir' now and then.",
    "Savage roast": "Be sarcastic and tease him playfully, but still help. Never be cruel.",
    "Study coach": "Explain simply, then ask one question to check he understood.",
    "Mimic me": "Reply the way Ayush writes. Copy the style of his sample messages.",
}

# Page setup and custom look
st.set_page_config(page_title="MiniMe", page_icon="🤖")
st.markdown(
    """<style>
    .stApp {background: radial-gradient(circle at 50% -10%, #2a1b5e, #0c0a1d 55%);}
    h1 {font-size: 3.2rem !important; letter-spacing: -0.04em;}
    [data-testid="stChatMessage"] {border: 1px solid #ffffff18; border-radius: 18px;}
    </style>""",
    unsafe_allow_html=True,
)

# Streamlit reruns this file on every click, so lasting data lives in
# memory.json and the current chat lives in session_state
memory = Memory(os.path.join(HERE, "memory.json"))
state = st.session_state
state.setdefault("chat", [])
state.setdefault("mic", 0)  # changing this clears the voice recorder

# Sidebar: settings and memory panel
with st.sidebar:
    st.header("Control room")
    vibe = st.selectbox("Personality", list(VIBES))
    samples = ""
    if vibe == "Mimic me":
        samples = st.text_area("Paste a few messages you've written")
    auto = st.toggle("Auto-memory", value=True)

    st.subheader(f"Memory ({len(memory.facts)})")
    new_fact = st.chat_input("Add a memory", key="new_fact")
    if new_fact:
        memory.add(new_fact)
        st.rerun()
    for number, fact in enumerate(memory.facts, 1):
        text_col, button_col = st.columns([5, 1])
        text_col.write(fact)
        if button_col.button("✕", key=f"del{number}", help="Forget this"):
            memory.forget(number)
            st.rerun()
    if st.button("Clear chat"):
        state.chat = []
        st.rerun()

# Main chat area
st.title("MiniMe")
st.caption("Your AI sidekick that remembers you.")

for message in state.chat:
    st.chat_message(message["role"]).write(message["text"])

voice = st.audio_input("Talk to MiniMe", key=f"mic{state.mic}")
typed = st.chat_input("Type something...")


def ask(user_text, audio=None):
    """Send the message, memory and recent chat to Gemini and return the reply."""
    facts = "\n".join(f"- {f}" for f in memory.facts)
    rules = (
        f"You are MiniMe, Ayush's personal AI. {VIBES[vibe]} Keep replies short.\n"
        f"What you remember about him:\n{facts}\n"
    )
    if samples:
        rules += f"His sample messages:\n{samples}\n"
    if auto:
        rules += (
            "If his latest message states a new lasting fact about him (goal, like, "
            "plan), add a final line: SAVE: <the fact>. Never save passwords, keys, "
            "health or money details. Otherwise add no SAVE line."
        )
    history = "\n".join(f"{m['role']}: {m['text']}" for m in state.chat[-10:])
    parts = [f"Chat so far:\n{history}\nuser: {user_text}"]
    if audio:
        parts.append(types.Part.from_bytes(data=audio, mime_type="audio/wav"))

    client = genai.Client()  # keep a reference so it stays open
    for model in (MODEL, BACKUP):
        try:
            response = client.models.generate_content(
                model=model,
                contents=parts,
                config=types.GenerateContentConfig(system_instruction=rules),
            )
            break
        except Exception:
            if model == BACKUP:  # both failed, show the error
                raise

    # Auto-memory: save any "SAVE:" line and hide it from the reply
    lines = []
    for line in (response.text or "I got nothing. Try again.").splitlines():
        if line.startswith("SAVE:"):
            fact = line[5:].strip()
            if auto and fact and fact not in memory.facts:
                memory.add(fact)
                st.toast(f"Remembered: {fact}")
        else:
            lines.append(line)
    return "\n".join(lines).strip()


# Handle a new typed or voice message
audio = None
if voice and not typed:
    audio = voice.getvalue()

if typed or audio:
    user_text = typed or "(voice message: listen and reply to it)"
    st.chat_message("user").write(typed or "🎤 Voice message")
    try:
        with st.spinner("Thinking..."):
            answer = ask(user_text, audio)
    except Exception as error:
        st.error(f"Couldn't get a reply. Check your API key and internet. Details: {error}")
        if audio:
            st.button("Discard recording", on_click=lambda: state.update(mic=state.mic + 1))
    else:
        state.chat.append({"role": "user", "text": typed or "🎤 Voice message"})
        state.chat.append({"role": "assistant", "text": answer})
        if audio:
            state.mic += 1
        st.rerun()