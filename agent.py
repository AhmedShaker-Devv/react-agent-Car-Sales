import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from tools import search_stock, calculate_installment

load_dotenv()
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "search_stock",
            "description": "Search dealership stock by car model and color. Returns matching cars with prices.",
            "parameters": {
                "type": "object",
                "properties": {
                    "model": {"type": "string", "description": "Car model, e.g. Tucson"},
                    "color": {"type": "string", "description": "Car color, e.g. white"},
                },
                "required": ["model", "color"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "calculate_installment",
            "description": "Calculate the monthly installment for a car price, number of years, and bank.",
            "parameters": {
                "type": "object",
                "properties": {
                    "price": {"type": "number", "description": "Car price in EGP"},
                    "years": {"type": "integer", "description": "Loan length in years"},
                    "bank": {"type": "string", "enum": ["NBE", "CIB", "Misr"]},
                },
                "required": ["price", "years", "bank"],
            },
        },
    },
]

question = input("Ask a question about cars: ")

messages = [
    {"role": "system", "content": "You are a car sales assistant. Use the tools to get real stock and prices. Never guess."},
    {"role": "user", "content": question},
]

for step in range(5): 
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        tools=TOOLS,
    )
    msg = response.choices[0].message

   
    if response.choices[0].finish_reason != "tool_calls":
        print("\nAnswer:", msg.content)
        break

   
    messages.append(msg)

    
    for call in msg.tool_calls:
        name = call.function.name
        args = json.loads(call.function.arguments)
        print("Action:", name, args)

        if name == "search_stock":
            result = search_stock(**args)
        elif name == "calculate_installment":
            result = calculate_installment(**args)
        else:
            result = "Unknown tool: " + name

        print("Observation:", result)

      
        messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "content": json.dumps(result),
        })