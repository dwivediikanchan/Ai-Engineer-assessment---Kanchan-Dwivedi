from app.services.llm_service import ask_groq


def query_data(question, df):

    prompt = f"""
You are an expert support-ticket data analyst.

DataFrame name: df

Columns:
{list(df.columns)}

Requirements:
1. Return ONLY one valid pandas expression.
2. Use dataframe 'df' only.
3. No markdown.
4. No explanation.
5. No comments.
6. No imports.
7. No file operations.
8. No system commands.
9. The expression must return a value.

Examples:

Question: How many tickets are unresolved?
Answer:
len(df[df['status'].str.lower() != 'resolved'])

Question:
{question}
"""

    # Step 1: get LLM output
    code = ask_groq(prompt)

    # Step 2: validate response
    if not code or len(code.strip()) == 0:
        return {
            "error": "Empty response from LLM",
            "generated_code": None
        }

    code = code.strip()

    # Step 3: clean markdown if any
    code = code.replace("```python", "").replace("```", "").strip()

    print("\nGenerated Code:", code)

    # Step 4: security blacklist
    blocked_words = [
        "import", "exec", "eval", "open", "__",
        "os", "sys", "subprocess", "shutil",
        "globals", "locals", "compile", "input",
        "write", "remove", "unlink", "rmdir",
        "pickle", "marshal"
    ]

    try:
        # Step 5: block unsafe patterns
        for word in blocked_words:
            if word in code.lower():
                raise ValueError(f"Unsafe operation detected: {word}")

        # Step 6: safe execution environment
        safe_globals = {
    "__builtins__": {
        "len": len,
        "sum": sum,
        "min": min,
        "max": max,
        "abs": abs,
        "float": float,
        "int": int,
        "str": str
    },
    "df": df
}

        # Step 7: execute expression
        result = eval(code, safe_globals)

        # Step 8: normalize output
        if hasattr(result, "to_dict"):
            return {
                "result": result.to_dict(),
                "generated_code": code
            }

        if hasattr(result, "tolist"):
            return {
                "result": result.tolist(),
                "generated_code": code
            }

        return {
            "result": (result),
            "generated_code": code
        }

    except Exception as e:
        return {
            "error": str(e),
            "generated_code": code
        }