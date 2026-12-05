import os
from pathlib import Path

import mysql.connector
from dotenv import load_dotenv
from groq import Groq


load_dotenv(Path(__file__).with_name(".env"))

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Pratibha@07",
    database="student_db",
)

cursor = conn.cursor()
cursor.execute("SELECT * FROM students")
data = cursor.fetchall()
print(data)
question = "give student count"

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "Answer using only the mysql data provided.",
        },
        {
            "role": "user",
            "content": f"{data}:{question}",
        },
    ],
    model="openai/gpt-oss-120b",
)

print(chat_completion.choices[0].message.content)

models = client.models.list()
for model in models.data:
    print(model.id)
