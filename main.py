import os
from dotenv import load_dotenv
from duckduckgo_search import DDGS
import google.generativeai as genai

# 1. Initial Setup
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    print(" Error: API Key not found in .env file!")
    exit()

# Configure Google Library
genai.configure(api_key=API_KEY)

# Select Model (Using Pro version for stability)
model = genai.GenerativeModel('gemini-pro')

# ---------------------------------------------------------
#  Tools
# ---------------------------------------------------------
def search_web(query):
    """Search the web using DuckDuckGo"""
    print(f"    Searching for: {query}...")
    try:
        results = DDGS().text(query, max_results=3)
        return str(results)
    except Exception as e:
        return f"Search Error: {e}"

# ---------------------------------------------------------
#  Agent Definitions (Independent Functions)
# ---------------------------------------------------------

def researcher_agent(topic):
    """Researcher Agent: Searches and returns raw data"""
    print("\n [1/3] Researcher Agent: Starting work...")
    # This agent uses the search tool
    raw_data = search_web(f"latest news about {topic}")
    return raw_data

def writer_agent(data):
    """Writer Agent: Writes an English summary"""
    print(" [2/3] Writer Agent: Summarizing...")
    
    prompt = f"""
    You are a professional news writer.
    Based on the following raw data, write a very short briefing.
    - Use exactly 3 bullet points.
    - Keep it strictly in English.
    
    Raw Data:
    {data}
    """
    response = model.generate_content(prompt)
    return response.text

def translator_agent(english_summary):
    """Translator Agent: Translates to Persian"""
    print(" [3/3] Translator Agent: Translating to Persian...")
    
    prompt = f"""
    You are a professional translator.
    Translate the following English text into fluent Persian (Farsi).
    - Keep the bullet points.
    - Do not add explanations.
    
    Text to translate:
    {english_summary}
    """
    response = model.generate_content(prompt)
    return response.text

# ---------------------------------------------------------
#  Main Execution (Orchestrator)
# ---------------------------------------------------------
if __name__ == "__main__":
    print("\n" + "="*40)
    print(" Smart News Assistant (Sequential Architecture)")
    print("="*40)
    
    user_topic = input("Topic of interest (e.g., AI, Barcelona, Bitcoin): ")
    
    if user_topic:
        try:
            # Step 1: Research
            research_result = researcher_agent(user_topic)
            
            # Step 2: Writing (Uses data from Step 1)
            english_summary = writer_agent(research_result)
            # print(f"\n--- Intermediate Summary ---\n{english_summary}\n") # For debugging

            # Step 3: Translation (Uses data from Step 2)
            persian_final = translator_agent(english_summary)
            
            print("\n" + "="*40)
            print(" Your Final Report:")
            print(persian_final)
            print("="*40)
            
        except Exception as e:
            print(f"\n❌ Connection Error: {e}")
            print("Please ensure your VPN is on.")
    else:
        print("No topic entered.")