import ollama

response = ollama.chat(
    model="lamma3",
    messages=[
        {
            "role": "system", 
            "content": "You are a voice assistant like JARVIS from Iron Man. give strait forward responsed"
        },
        {
            "role": "user", 
            "content": "hello world"
        }
    ]
)

print("JARVIS:", response['message']['content'])