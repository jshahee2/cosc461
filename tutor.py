from openai import OpenAI

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key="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"
)

print("Python AI Tutor initialized. Type 'quit' to exit.")

while True:
    user_input = input("\nYou: ")
    if user_input.lower() == 'quit':
        break

    if 'def' in user_input or 'error' in user_input or 'bug' in user_input:
        mode = 'debug'
    elif 'exercise' in user_input or 'practice' in user_input:
        mode = 'exercise'
    elif 'explain' in user_input or 'what is' in user_input:
        mode = 'explain'
    elif 'example' in user_input or 'show' in user_input:
        mode = 'example'
    else:
        mode = 'feedback'

    messages = [
        {'role': 'system', 'content': f'You are a Python tutor. The current mode is {mode}. Format your response exactly like this: 1. Concept Explanation 2. Code Example 3. Practice Exercise 4. Feedback.'},
        {'role': 'user', 'content': user_input}
    ]

    response = client.chat.completions.create(
        model='llama-3.1-8b-instant',
        messages=messages
    )

    print("\nTutor:\n" + response.choices[0].message.content)
    
    tokens = response.usage.total_tokens
    print(f"\n[System Info: Token usage for this request: {tokens}]")