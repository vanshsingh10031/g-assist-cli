import ollama


def draft_email(topic):
    """
    Generate a professional email using local AI
    """

    prompt = f"""
Write a professional email.

Topic: {topic}

Format:
Subject: ...
Body: ...

Keep it clear, polite, and professional.
"""

    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "system", "content": "You are an expert email writer."},
            {"role": "user", "content": prompt}
        ]
    )

    return response['message']['content']
