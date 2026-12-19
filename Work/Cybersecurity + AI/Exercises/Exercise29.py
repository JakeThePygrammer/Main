import sys
import ollama
while True:
    message = input("Enter a message to talk to the AI bot(enter 'exit' to exit): ")

    if message == "exit":
        sys.exit()

    response = ollama.chat(
    model="llama3.2:3b",
    messages=[
    {"role": "user", "content": message}
    ],
    options={
    "num_gpu": 0
    }
    )

    print(response.message.content)