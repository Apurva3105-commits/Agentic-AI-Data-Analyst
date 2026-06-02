import requests
import textwrap


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "phi3:mini"


def ask_mistral(prompt):

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        # Debug print
        print("OLLAMA RESPONSE:")
        print(result)

        if "response" not in result:
            raise Exception(
                f"Ollama returned unexpected response: {result}"
            )

        return result["response"]

    except Exception as e:
        raise Exception(
            f"Failed to communicate with Ollama: {str(e)}"
        )


def clean_code(code):

    if not code:
        return ""

    # Remove markdown blocks
    code = code.replace("```python", "")
    code = code.replace("```", "")

    # Remove indentation
    code = textwrap.dedent(code)

    # Remove extra spaces
    code = code.strip()

    return code


def generate_pandas_code(df, question):

    columns = list(df.columns)

    prompt = f"""
You are an expert Python pandas developer.

DataFrame name is df.

Available columns:
{columns}

User question:
{question}

Rules:
1. Generate ONLY executable pandas code.
2. Do NOT explain anything.
3. Do NOT use markdown.
4. Use ONLY available columns.
5. Store final output in a variable named result.
6. Return a single code block only.

Examples:

Question:
What are total sales?

Answer:
result = df["sales"].sum()

Question:
Show sales by region

Answer:
result = df.groupby("region")["sales"].sum()

Question:
Top 3 products by sales

Answer:
result = df.groupby("product")["sales"].sum().sort_values(ascending=False).head(3)

Generate code:
"""

    raw_code = ask_mistral(prompt)

    cleaned_code = clean_code(raw_code)

    return cleaned_code