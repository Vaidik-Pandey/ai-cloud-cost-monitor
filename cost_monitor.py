import json
import os
from groq import Groq
from dotenv import load_dotenv

# 1. Load the secret API key from the .env file
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("ERROR: Could not find GROQ_API_KEY in .env file.")
    exit()

# Initialize the AI client
client = Groq(api_key=api_key)

# 2. Read the simulated AWS billing data
print("Reading billing data...")
with open('billing_data.json', 'r') as file:
    billing_data = json.load(file)

# 3. Process the data into a simple text format for the AI to read
total_cost = billing_data["TotalCost"]
services = billing_data["Services"]

cost_summary = f"Total AWS Bill: ${total_cost}\n\nBreakdown by Service:\n"
for service in services:
    cost_summary += f"- {service['ServiceName']}: ${service['Cost']} ({service['UsageAmount']})\n"

print("\n--- Data to be analyzed by AI ---")
print(cost_summary)
print("---------------------------------\n")

# 4. Send the data to the AI (LLM) for analysis
print("Asking AI to analyze the cloud costs... (this takes a few seconds)")

# The prompt we are sending to the AI
prompt = f"""
You are an expert Cloud FinOps Engineer. I am providing you with an AWS bill summary.
Please analyze this data and provide:
1. A brief summary of where the money is being spent.
2. Two specific recommendations on how to optimize costs (e.g., using Savings Plans, downsizing, or changing storage tiers).
Keep the response professional, clear, and under 150 words.

Here is the data:
{cost_summary}
"""

# Call the Groq API
chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": prompt,
        }
    ],
    model="openai/gpt-oss-20b", # Using OpenAI GPT-OSS-20B
)

# 5. Print the AI's response
print("\n===========================================")
print("🤖 AI COST OPTIMIZATION REPORT:")
print("===========================================\n")
print(chat_completion.choices[0].message.content)
print("\n===========================================")