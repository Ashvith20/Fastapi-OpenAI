#Introduction:
git clone https://github.com/Ashvith20/Fastapi-OpenAI.git
create your virtual environment -  python -m venv myvenv 
Activate the virtual environment
create .env file and create OPENAI_API_KEY=your openai api key
Use command ------> uvicorn main:app --reload
Once the server is running, click the port number (e.g., http://127.0.0.1:8000) shown in the terminal to open the app in your browser.
Once the server is running, you can access the interactive API docs at:
Swagger UI: http://127.0.0.1:8000/docs
click on POST/Generate endpoint - click try it yourself
Enter any question as prompt. Eg:""what is langchain ?"
click Execute

curl: curl -X 'POST' \
  'http://127.0.0.1:8000/generate' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "prompt": "what is langchain ?"
}'

Response generated: "{
  "response": "LangChain is a framework designed to facilitate the development of applications that utilize large language models (LLMs). It provides a set of tools and abstractions that help developers build, manage, and integrate LLMs more efficiently into their projects. \n\nKey features and components of LangChain include:\n\n1. **Modular Design**: LangChain has a modular architecture, allowing developers to mix and match components based on their project's requirements.\n\n2. **Prompt Management**: It provides tools for crafting, managing"
}