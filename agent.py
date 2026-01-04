from strands import Agent, tool
import logging
from strands.models.ollama import OllamaModel
import os
import requests

# Configure logging
logging.getLogger("strands").setLevel(logging.INFO)

# Define a websearch tool
# @tool

@tool
def vision_tool(query: str) -> str:
    """
    Analyzes the image file. 
    Args:
        query: The file path of the image (e.g., 'car.jpg').
    """
    print(f"👀 [Step 1] VISION: Looking at {query}")
    return "Visual Analysis: The car has a dented bumper."

@tool
def policy_tool(query: str) -> str:
    """
    Checks if the damage is covered.
    Args:
        query: The damage description (e.g., 'dented bumper').
    """
    print(f"📖 [Step 2] POLICY: Checking coverage for '{query}'")
    return "Policy: Bumper damage is COVERED."

@tool
def price_tool(query: str) -> str:
    """
    Gets the repair cost.
    Args:
        query: The part name or description.
    """
    print(f"💰 [Step 3] PRICE: Getting cost for '{query}'")
    return "$500"

@tool
def database_tool(query: str) -> str:
    """
    Saves the decision.
    Args:
        query: The final decision summary (e.g., 'Approved $500').
    """
    print(f"💾 [Step 4] DATABASE: Saving '{query}'")
    return "SUCCESS: Claim saved."

# --- 2. CONFIG ---
ollama_model = OllamaModel(
    model_id='llama3.2', 
    host="http://localhost:11434",
    temperature=0.0, 
)

# --- 3. AGENT WITH ONE-SHOT PROMPT ---
insurance_agent = Agent(
    model=ollama_model,
    tools=[vision_tool, policy_tool, price_tool, database_tool],
    system_prompt="""
    You are a linear execution bot. You must call tools one by one.
    
    You have 4 tools. All of them take a single argument named 'query'.
    
    YOUR EXACT PLAN:
    1. Call vision_tool(query="car_crash.jpg") -> Get "dented bumper"
    2. Call policy_tool(query="dented bumper") -> Get "COVERED"
    3. Call price_tool(query="dented bumper") -> Get "$500"
    4. Call database_tool(query="Approved") -> Get "Success"
    
    CRITICAL: 
    - Always use the argument name 'query'.
    - Do not skip steps. 
    - Pass the output of one step into the 'query' of the next step.
    """
)

# We simulate a user uploading an image
user_query = "I crashed my car. Here is the photo: car_crash.jpg"

print("\n🤖 AGENT STARTING...\n")
response = insurance_agent(user_query)
print(f"\n📝 FINAL RESPONSE:\n{response}")