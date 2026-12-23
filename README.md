MiniMe 🤖

A personal AI assistant that remembers you. Talk or type to it, and it uses what it has learned about you in later answers.

Built with Python, Streamlit and Google's Gemini API, with AI help. It is my first step towards a long-term goal: an AI that can replicate me.

Features
Text and voice chat in a web app
Long-term memory that survives restarts
Auto-memory: picks up lasting facts from your messages
Memory panel to view, add and delete facts
Personalities: Chill buddy, Jarvis, Savage roast, Study coach and Mimic me
Backup model if the main one fails
Terminal version with simple commands
How it works

The model itself does not remember anything. The program saves facts in memory.json and sends them, with the recent chat, along with every message.

You -> MiniMe (memory + recent chat) -> Gemini -> reply
Run it (Windows PowerShell)

You need Python and a Gemini API key.

powershell
git clone https://github.com/AyushTripathi2007/Minime_chatbot.git
cd Minime_chatbot
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
$env:GEMINI_API_KEY="your-key"
python -m streamlit run app.py --theme.base dark --theme.primaryColor "#8b7bff"
Terminal version

Run python main.py, then type normally or use:

Command	What it does
/remember <fact>	Save a fact
/list	Show saved facts
/forget <number>	Delete a fact
/exit	Quit
Project files
File	Purpose
app.py	Web app
main.py	Terminal version
assistant.py	Gemini calls for the terminal version
memory.py	Saving and loading facts
Privacy and limits
Saved facts, messages and voice clips are sent to Google. Do not share sensitive information.
Built for one user: everyone using the same running app shares one memory.

https://github.com/user-attachments/assets/1fb152e5-c233-4b11-8e01-1e8ad73043ea




