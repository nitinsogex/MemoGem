# 🧠 MemoGem  
*A Smart Local Q&A Assistant powered by Google Gemini with built-in memory and fuzzy caching.*

---

## 📖 Overview

**MemoGem** is a Python-based Q&A assistant that uses **Google Gemini’s Generative AI API** (`google-genai`) to answer questions efficiently — while minimizing API calls.

It remembers past questions and answers in a **local SQLite cache** and uses **fuzzy matching** to recognize similar queries (e.g., “What is GenAI?” vs “What are GenAI?”).  
If it finds a match, MemoGem reuses the cached response instantly — saving both time and free-tier quota.

---

## ⚙️ How MemoGem Works

### 🧩 Architecture
1. **`main.py`** – Command-line interface and application entry point.  
2. **`gemini_client.py`** – Handles Gemini API calls.  
3. **`cache.py`** – Manages the SQLite cache and usage limits.  
4. **`fuzzy.py`** – Handles normalization and fuzzy matching of similar questions.  
5. **`config.py`** – Stores all configuration constants (model name, limits, etc.).  

### 🔁 Flow
1. You ask a question via the CLI.  
2. MemoGem checks the SQLite cache for:
   - Exact matches,  
   - Normalized matches (case/punctuation removed),  
   - Fuzzy matches (using `difflib`).  
3. If a match is found → cached answer is returned.  
4. If not → it calls the Gemini API, stores the answer, and adds it to the cache.  

This design means you’ll **rarely repeat an API call** for the same or similar question.

---

## 🚀 Setup and Installation

### 1. Clone or download the project
```bash
git clone https://github.com/yourusername/MemoGem.git
cd MemoGem
```
### 2. Install dependencies

*Install the official Google Generative AI SDK:*
```
pip install google-genai
```
(No other external libraries required — difflib and sqlite3 are built into Python.)

---
## 🔑 Setting up the Environment Variable

The Gemini SDK requires an API key stored in the environment variable GEMINI_API_KEY.
This key authenticates your app when making API calls.

### Step 1 — Get your API Key

* Visit Google AI Studio
* "**Create API key**" (for the Gemini API).
* Copy the key string.

### Step 2 — Set the Environment Variable

* 🐧 macOS / Linux
```
export GEMINI_API_KEY="your_api_key_here"
```
To make it permanent, add the above line to your shell config file (e.g., ~/.bashrc or ~/.zshrc).
* 🪟 Windows (PowerShell)
```
setx GEMINI_API_KEY "your_api_key_here"
```
### Step 3 — Verify it’s set
```
echo $GEMINI_API_KEY      # macOS / Linux
echo %GEMINI_API_KEY%     # Windows
```
You should see your API key printed.

---
## 🧠 How MemoGem Saves Your API Quota

✅ Caches every Q→A pair in cache.db

✅ Uses fuzzy matching (difflib) to detect reworded questions

✅ Optionally limits daily calls to avoid hitting rate caps

✅ Can be extended to use embeddings for semantic matching later

---
## 💎 Why MemoGem?

* **“Memo” → remembers your past questions.**
* **“Gem” → powered by Gemini, and a “gem” of an AI assistant.**
* **Small, fast, and cost-efficient.**

---
## 👨‍💻Author: Nitin Soge (MemoGem Developer)
### License: MIT
### Powered by: Google Gemini API