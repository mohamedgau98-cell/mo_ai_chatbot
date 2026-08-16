# MO AI — Data Science Chatbot

A web-based AI chatbot for Data Science learning. Built with
**Streamlit** (browser interface) and **Ollama** (free, local AI
model — no API key or payment required).

This project includes **two versions** of the chatbot:

| File | Mode | Description |
|---|---|---|
| `app_quiz.py` | **Quiz mode** | MO AI asks YOU Data Science questions and gives feedback on your answers. |
| `app_assistant.py` | **Assistant mode** | YOU ask MO AI Data Science questions and it answers and teaches you. |

Both run independently — use whichever fits your need, or run both.

---

## 1. Requirements

- Python 3.9 or newer
- [Ollama](https://ollama.com/download) installed on your computer
- At least 8GB RAM recommended (for the `llama3` model)

---

## 2. One-Time Setup

### Step 1 — Install Ollama
Download and install from: https://ollama.com/download
Restart your computer after installing.

### Step 2 — Pull the AI model
Open a terminal (Command Prompt / PowerShell) and run:
```
ollama pull llama3
```
This downloads the model (~4–5GB). It only needs internet this one time.

If your computer has low RAM, or you want faster responses, use a
smaller model instead:
```
ollama pull llama3.2:3b
```
(If you do this, open whichever app file you're using and change
`MODEL = "llama3"` to `MODEL = "llama3.2:3b"`.)

### Step 3 — Install Python dependencies
In the project folder, run:
```
pip install -r requirements.txt
```

---

## 3. Running the App

**For Quiz mode** (AI asks you questions):
```
streamlit run app_quiz.py
```

**For Assistant mode** (you ask AI questions):
```
streamlit run app_assistant.py
```

Your browser will open automatically at `http://localhost:8501`
(or `8502` if one is already running). If it doesn't open
automatically, copy that link into your browser.

You can run both at the same time — Streamlit will assign each a
different port automatically.

---

## 4. Sharing With Others

Ollama runs locally, so "others" can use your chatbot in two ways:

**Option A — Same WiFi network (easiest, free)**
When you run either app, the terminal will show a "Network URL"
(something like `http://192.168.x.x:8501`). Anyone on the same
WiFi network can open that link in their browser and use your
chatbot — no installation needed on their side.

**Option B — Deploy online for anyone to access**
To make it accessible to anyone, anywhere, you would deploy it to
a cloud server (e.g. Streamlit Community Cloud). However, Ollama
needs to run on the same machine as the app, so a cloud deployment
would require either running Ollama on a cloud server, or switching
the app to use a paid API (like Anthropic's Claude) instead of
Ollama. Ask if you want help setting this up.

---

## 5. Project Structure

```
MO_AI_Chatbot/
├── app_quiz.py        # Quiz mode: AI asks you questions
├── app_assistant.py   # Assistant mode: you ask AI questions
├── requirements.txt   # Python dependencies
└── README.md          # This file
```

---

## 6. Troubleshooting

**"Cannot connect to Ollama" error in the app**
- Make sure Ollama is installed and has been run at least once.
- Confirm the model is downloaded: run `ollama list` in a terminal
  and check that `llama3` appears.

**`ollama` command not recognized**
- Restart your computer after installing Ollama so it's added to
  your system PATH.

**App is slow to respond**
- Both apps stream responses word-by-word and cap reply length for
  speed. If it's still slow, this is normal for local models on
  modest hardware — try `ollama pull llama3.2:3b` and switch the
  `MODEL` variable in the app file for faster responses.