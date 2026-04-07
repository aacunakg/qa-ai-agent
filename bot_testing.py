import os
import argparse
import subprocess
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from atlassian import Jira
from dotenv import load_dotenv

# --- 1. SET UP ---

parser = argparse.ArgumentParser(description="AI QA Chatbot")
parser.add_argument("tickets", nargs= '+', help="List of JIRA ticket IDs")
# nargs='+' allows multiple arguments: python bot.py --tickets KGQA-134 KGQA-135
args = parser.parse_args()

if not args.tickets:
    print("⚠️ You didn't specify the ticket. Using default: KGQA-134")
    TICKET_LIST = ["KGQA-134"]
else:
    TICKET_LIST = args.tickets

#CONFIGURATION
load_dotenv()
JIRA_URL = os.getenv("JIRA_URL")
JIRA_USER = os.getenv("JIRA_USER")
JIRA_TOKEN = os.getenv("JIRA_TOKEN")

# --- 2. CONNECT AI & LOAD POM DOCS ---
print("🔌 Connecting to Ollama...")
try:
    llm = ChatOllama(model="llama3", temperature=0)
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
except Exception:
    exit("❌ Ollama not running.")

print("📂 Reading Framework Documentation...")
docs_file = "framework_doc.txt"
if not os.path.exists(docs_file):
    exit("❌ Error: framework_doc.txt not found.")

with open(docs_file, "r") as f:
    framework_context = f.read()

# VECTORIZE DOCS (POM)
vector_db = Chroma.from_texts(
    texts=[framework_context],
    embedding=embeddings,
    collection_name="pom_context"
)

# THE ONE SHOT EXAMPLE ("Vaccine")

POM_EXAMPLE = """
from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()

        # Instantiate POM
        login_p = LoginPage(page)
        inventory_p = InventoryPage(page)

        # Logic
        login_p.navigate()
        login_p.login("standard_user", "secret_sauce")

        # Assertion
        actual_title = inventory_p.get_title()
        assert "Products" in actual_title

        print("Test Passed!")
        browser.close()

if __name__ == "__main__":
    run()
"""

prompt_template = ChatPromptTemplate.from_template ("""
You are a Senior QA Automation Engineer.
Your goal is to write a Playwright script that tests EXACTLY what the Jira Ticket asks for.

INPUTS:
1. JIRA TICKET: {jira_context}
2. FRAMEWORK DOCS: {framework_context}

CRITICAL RULES:
1. **SCOPE ADHERENCE**: Read the JIRA TICKET carefully. Only script the steps explicitly mentioned there. 
   - If the ticket says "Login", ONLY script the Login. 
   - Do NOT add "Add to Cart" or "Checkout" steps unless the ticket asks for them.
2. **SYNTAX**: Use the structure from the EXAMPLE code below (imports, classes, assertions).
3. **ASSERTIONS**: Add a valid assertion based on the ticket goal (e.g., check URL, check title, check error message).
4. **NO MARKDOWN IN CODE**: Do NOT format strings with underscores (_) or asterisks (*). Keep strings plain (e.g., "Success", not "_Success_").

EXAMPLE OF CODE STRUCTURE (Follow the syntax, NOT the logic):
{example_code}
""")

# --- 3. FACTORY FUNCTION (THE LOOP LOGIC) ---
def process_ticket(ticket_id):
    print(f"\nExample processing: {ticket_id}...")

    # A. Get Data from Jira
    try:
        jira = Jira(url=JIRA_URL, username=JIRA_USER, password=JIRA_TOKEN)
        issue = jira.issue(ticket_id)
        desc = issue['fields']['description'] or "No description"
        summary = issue['fields']['summary']
        jira_context = f"Ticket: {ticket_id}\nTitle: {summary}\nDescription: {desc}"
        print(f"   ✅ Downloaded data for {ticket_id}")
    except Exception as e:
        print(f"   ❌ Failed to download {ticket_id}: {e}")
        return  # Skip to next ticket

    # B. GENERATE CODE (RAG)
    print(f"   🧠 AI is coding {ticket_id}...")
    chain = prompt_template | llm
    response = chain.invoke({
        "jira_context": jira_context,
        "framework_context": framework_context,
        "example_code": POM_EXAMPLE
    })

    # C. CLEAN CODE
    raw_content = response.content
    clean_code = ""
    if "```" in raw_content:
        parts = raw_content.split("```")
        for part in parts:
            if "from playwright" in part or "import " in part:
                clean_code = part.replace("python", "", 1).strip()
                break
        if not clean_code: clean_code = max(parts, key=len).strip()
    else:
        clean_code = raw_content.strip()

    # D. SAVE THE CODE
    # Replaces KGQA-134 with test_KGQA_134.py
    filename = f"test_{ticket_id.replace('-', '_')}.py"

    with open(filename, "w") as f:
        f.write(clean_code)
    print(f"   💾 Saved to '{filename}'")

    # E. Run Code (Optional - You might want to run them all at the end)
    print(f"   🚀 Running {filename}...")
    try:
        subprocess.run(["python", filename], check=True)
        print(f"   🎉 {ticket_id} PASSED!")
    except subprocess.CalledProcessError:
        print(f"   ❌ {ticket_id} FAILED during execution.")


# 4. MAIN EXECUTION LOOP
print(f"🏭 Starting Batch Process for {len(TICKET_LIST)} tickets...")

for ticket in TICKET_LIST:
    process_ticket(ticket)

print("\n🏁 Batch Process Finished.")