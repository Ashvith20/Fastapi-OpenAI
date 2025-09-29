# FastAPI + OpenAI Integration 

This project demonstrates how to integrate **FastAPI** with **OpenAI** to build a simple API for generating responses from prompts.

---

##  Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/Ashvith20/Fastapi-OpenAI.git
   cd Fastapi-OpenAI
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv myvenv
   ```

3. **Activate the virtual environment**
   - On Windows:
     ```bash
     myvenv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source myvenv/bin/activate
     ```

4. **Create a `.env` file** in the root directory and add your OpenAI API key:
   ```env
   OPENAI_API_KEY=your_openai_api_key
   ```

5. **Run the server**
   ```bash
   uvicorn main:app --reload
   ```

---

##  Accessing the Application

- Once the server is running, open the link shown in your terminal (default: [http://127.0.0.1:8000](http://127.0.0.1:8000)) in your browser.
- Interactive API docs are available at:
  - **Swagger UI** → [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## How to Use

1. Go to **Swagger UI**.
2. Click on the **POST /generate** endpoint → *Try it out*.
3. Enter any question as a prompt, for example:
   ```json
   {
     "prompt": "what is langchain ?"
   }
   ```
4. Click **Execute**.

---

## Example with `curl`

```bash 
curl -X 'POST'   'http://127.0.0.1:8000/generate'   -H 'accept: application/json'   -H 'Content-Type: application/json'   -d '{
  "prompt": "what is langchain ?"
}'
```

---

##  Sample Response

```json
{
  "response": "LangChain is a framework designed to facilitate the development of applications that utilize large language models (LLMs). It provides a set of tools and abstractions that help developers build, manage, and integrate LLMs more efficiently into their projects.\n\nKey features and components of LangChain include:\n\n1. **Modular Design**: LangChain has a modular architecture, allowing developers to mix and match components based on their project's requirements.\n\n2. **Prompt Management**: It provides tools for crafting, managing"
}
```

---

##  Notes
- Make sure your **OpenAI API key** is valid.
- Restart the server if you update environment variables.

---