from openai import OpenAI
# Initialize the client with your API key

client=OpenAI(
    api_key="<your api key >"
)

# Make a request
response = client.chat.completions.create(
    model="gpt-4o-mini",  # fast + cheap model
    messages=[
        {"role": "system", "content": "You are Jarvis, a helpful AI assistant."},
        {"role": "user", "content": "Tell me a fun fact about space."}
    ]
)

# Print the reply
print(response.choices[0].message.content)