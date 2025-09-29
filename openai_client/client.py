from dotenv import load_dotenv
load_dotenv()
import os
import openai

api_key=os.getenv("OPENAI_API_KEY")
#client=OPENAI(api_key=api_key)

def generate_text(prompt:str)-> str:

    try:
        response=openai.chat.completions.create(
            model ="gpt-4o-mini",
            messages=[{"role":"user", "content": prompt}],
            max_tokens=100
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"