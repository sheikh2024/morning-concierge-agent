# ☕ Intelligent Morning Briefing Agent (ADK Edition)

A multi-agent concierge system built with **Google Agent Development Kit (ADK)** and **Gemini 2.0 Flash**.

This agent autonomously researches a topic, summarizes the key points, and translates them into Persian/Farsi for the user.

## 🏗 Architecture
This project uses a **Hierarchical Agent Pattern**:

1.  **Root Coordinator:** The main brain that manages the workflow.
2.  **Research Agent:** Uses `DuckDuckGo` tool to fetch live web data.
3.  **Writer Agent:** Synthesizes raw data into a clean 3-bullet summary.
4.  **Translator Agent:** Localizes the content for Persian speakers.

## 🛠 Technologies
* Python 3.10+
* **Google ADK (Agent Development Kit)**
* Google Gemini API
* DuckDuckGo Search

## 🚀 How to Run
1.  Clone the repo.
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Create a `.env` file and add your API key:
    ```text
    GOOGLE_API_KEY=your_key_here
    ```
4.  Run the agent:
    ```bash
    python main.py
    ```