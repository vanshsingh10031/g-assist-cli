import pywhatkit as kit
import datetime
import time


def send_whatsapp_message(phone_number, message):
    """
    Send message instantly
    """
    try:
        print(f"📤 Sending WhatsApp message to {phone_number}...")
        kit.sendwhatmsg_instantly(phone_number, message, wait_time=10, tab_close=True)
        print("✅ Message sent successfully!")
    except Exception as e:
        print("❌ Error:", e)


def schedule_whatsapp_message(phone_number, message, hour, minute):
    """
    Schedule WhatsApp message at specific time
    """
    try:
        print(f"⏰ Scheduling message to {phone_number} at {hour}:{minute}...")
        kit.sendwhatmsg(phone_number, message, hour, minute, wait_time=20, tab_close=True)
        print("✅ Message scheduled successfully!")
    except Exception as e:
        print("❌ Error scheduling:", e)
