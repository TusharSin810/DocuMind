from groq import Groq

from app.core.config import (
    GROQ_API_KEY,
    GROQ_MODEL,
)


class LLMService:

    def __init__(self):
        self.client = Groq(
            api_key=GROQ_API_KEY
        )

    def generate(self, prompt):

        response = self.client.chat.completions.create(

            model=GROQ_MODEL,

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0.4
        )

        return response.choices[0].message.content