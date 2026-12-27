import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

response = client.chat.complete(
    model="mistral-5-0-flash",
    messages=[
        {
            "role": "user",
            "content": "Hello, Tensor! I want to ask questions and build simple games. How can you help?",
        }
    ],
)

print(response.choices[0].message.content)
