from openai import OpenAI

from config.setting import GROQ_API_KEY 

client = OpenAI(

    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

def ask_ai(question):
    response=client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role":"user",
                "content":question
            }
        ],

    )
    return response.choices[0].message.content