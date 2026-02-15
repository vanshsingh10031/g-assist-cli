import ollama
from tools.todo_tool import add_task, list_tasks
from tools.whatsapp_tool import send_whatsapp_message, schedule_whatsapp_message
from tools.email_tool import draft_email
from tools.contact_tool import get_contact_number


def ask_ai(prompt):

    # Intent classification
    intent_check = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "system",
                "content": """
Classify intent.

TASK: <task>

WHATSAPP_NUMBER: <phone>|<message>

WHATSAPP_CONTACT: <contact>|<message>

WHATSAPP_SCHEDULE: <contact>|<message>|<hour>|<minute>

EMAIL: <topic>

Otherwise:
CHAT
"""
            },
            {"role": "user", "content": prompt}
        ]
    )

    intent = intent_check['message']['content'].strip()

    print("DEBUG INTENT:", intent)

    # ==========================
    # TASK
    # ==========================
    if intent.startswith("TASK:"):

        task = intent.replace("TASK:", "").strip()
        add_task(task)

        return f"✅ Task added: {task}"

    # ==========================
    # WHATSAPP BY NUMBER
    # ==========================
    elif intent.startswith("WHATSAPP_NUMBER:"):

        data = intent.replace("WHATSAPP_NUMBER:", "").strip()

        try:
            phone, message = data.split("|", 1)
            send_whatsapp_message(phone.strip(), message.strip())

            return "✅ WhatsApp message sent!"

        except:
            return "❌ Failed to send WhatsApp message."

    # ==========================
    # WHATSAPP BY CONTACT
    # ==========================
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

        except:
            return "❌ Failed to send message"

    # ==========================
    # WHATSAPP SCHEDULE
    # ==========================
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

        except:
            return "❌ Failed to schedule message"

    # ==========================
    # EMAIL DRAFT
    # ==========================
    elif intent.startswith("EMAIL:"):

        topic = intent.replace("EMAIL:", "").strip()

        email = draft_email(topic)

        return f"\n📧 Email Draft:\n\n{email}"

    # ==========================
    # NORMAL CHAT
    # ==========================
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


# ==========================
# MAIN LOOP
# ==========================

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
