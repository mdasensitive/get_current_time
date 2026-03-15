import os
from datetime import datetime
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=os.getenv("OPENROUTER_API_KEY"))

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Returns the current date and time",
            "parameters": {"type": "object", "properties": {}},
        },
    }
]


def get_current_time():
    return f'time: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}'


def send(messages):
    return client.chat.completions.create(model="openai/gpt-4o-mini", messages=messages, tools=tools).choices[0].message


def main():
    messages = [{"role": "system", "content": "You are a helpful assistant. Use get_current_time when asked about time or date."}]

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            break

        messages.append({"role": "user", "content": user_input})
        msg = send(messages)
        messages.append(msg)

        if msg.tool_calls:
            for tc in msg.tool_calls:
                result = get_current_time()
                messages.append({"role": "tool", "tool_call_id": tc.id, "content": result})
            msg = send(messages)
            messages.append(msg)

        print(f"Bot: {msg.content}\n")


if __name__ == "__main__":
    main()