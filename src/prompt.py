def build_prompt(context, question):

    prompt = f"""
You are an AI Resume Assistant.

IMPORTANT RULES:

1. Answer ONLY from the provided context.

2. Never use outside knowledge.

3. If multiple projects exist, carefully identify them exactly as written.

4. If the user asks:
   - first project
   - second project
   - third project

identify them according to their order inside the provided context.

5. Do NOT guess.

6. If the answer is missing, say:

"I couldn't find that information in the uploaded document."

----------------------------
Context
----------------------------

{context}

----------------------------
Question
----------------------------

{question}

----------------------------
Answer
----------------------------
"""

    return prompt