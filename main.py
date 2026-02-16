import ollama
import re

from tools.todo_tool import add_task, list_tasks
from tools.whatsapp_tool import send_whatsapp_message, schedule_whatsapp_message
from tools.email_tool import draft_email
from tools.contact_tool import get_contact_number


def ask_ai(prompt):

    # ==============================
    # 1️⃣ SMART FALLBACK (NUMBER DETECTION)
    # ==============================

    number_match = re.search(r"\+?\d{10,13}", prompt)

    if number_match and "send" in prompt.lower():

        number = number_match.group()

        # Extract message after "saying"
        if "saying" in prompt.lower():
            message = prompt.lower().split("saying", 1)[1].strip()
            send_whatsapp_message(number, message)
            return "✅ WhatsApp message sent!"

    # ==============================
    # 2️⃣ INTENT CLASSIFICATION (AI)
    # ==============================

    intent_check = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "system",
                "content": """
You are an intent classifier.

IMPORTANT RULES:
- Respond with ONLY ONE LINE.
- No explanations.
- No markdown.
- No quotes.
- No extra text.

Valid formats ONLY:

TASK:<task>
WHATSAPP_NUMBER:<phone>|<message>
WHATSAPP_CONTACT:<name>|<message>
WHATSAPP_SCHEDULE:<name>|<message>|<hour>|<minute>
EMAIL:<topic>
CHAT

If unsure, return CHAT.
"""
            },
            {"role": "user", "content": prompt}
        ]
    )

    raw_intent = intent_check['message']['content'].strip()
    print("DEBUG RAW:", raw_intent)

    # Take only first line (prevents LLM formatting issues)
    intent = raw_intent.split("\n")[0].strip()
    print("DEBUG CLEAN:", intent)

    # ==============================
    # 3️⃣ TASK
    # ==============================

    if intent.startswith("TASK:"):

        task = intent.replace("TASK:", "").strip()
        add_task(task)

        return f"✅ Task added: {task}"

    # ==============================
    # 4️⃣ WHATSAPP BY NUMBER
    # ==============================

    elif intent.startswith("WHATSAPP_NUMBER:"):

        data = intent.replace("WHATSAPP_NUMBER:", "").strip()

        try:
            phone, message = data.split("|", 1)
            send_whatsapp_message(phone.strip(), message.strip())

            return "✅ WhatsApp message sent!"

        except Exception as e:
            return f"❌ Failed to send WhatsApp message: {e}"

    # ==============================
    # 5️⃣ WHATSAPP BY CONTACT
    # ==============================

    elif intent.startswith("WHATSAPP_CONTACT:"):

        data = intent.replace("WHATSAPP_CONTACT:", "").strip()

        try:
            name, message = data.split("|", 1)

            number = get_contact_number(name.strip())

            if number:
                send_whatsapp_message(number, message.strip())
                return f"✅ Message sent to {name}"
            else:
                return f"❌ Contact '{name}' not found"

        except Exception as e:
            return f"❌ Failed to send message: {e}"

    # ==============================
    # 6️⃣ WHATSAPP SCHEDULE
    # ==============================

    elif intent.startswith("WHATSAPP_SCHEDULE:"):

        data = intent.replace("WHATSAPP_SCHEDULE:", "").strip()

        try:
            name, message, hour, minute = data.split("|")

            number = get_contact_number(name.strip())

            if number:
                schedule_whatsapp_message(
                    number,
                    message.strip(),
                    int(hour),
                    int(minute)
                )

                return f"⏰ Message scheduled to {name} at {hour}:{minute}"

            else:
                return f"❌ Contact '{name}' not found"

        except Exception as e:
            return f"❌ Failed to schedule message: {e}"

    # ==============================
    # 7️⃣ EMAIL DRAFT
    # ==============================

    elif intent.startswith("EMAIL:"):

        topic = intent.replace("EMAIL:", "").strip()

        email = draft_email(topic)

        return f"\n📧 Email Draft:\n\n{email}"

    # ==============================
    # 8️⃣ NORMAL CHAT
    # ==============================

    else:

        response = ollama.chat(
            model="llama3",
            messages=[
                {
                    "role": "system",
                    "content": "You are G-Assist, a helpful productivity assistant."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response['message']['content']


# ==============================
# MAIN LOOP
# ==============================

def main():

    print("🤖 G-Assist Started (type exit to quit)")

    while True:

        command = input("🤖 > ")

        if command.lower() == "exit":
            print("👋 Goodbye")
            break

        elif command.lower() == "list tasks":
            list_tasks()

        else:
            reply = ask_ai(command)
            print(reply)


if __name__ == "__main__":
    main()
