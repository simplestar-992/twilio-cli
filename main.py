#!/usr/bin/env python3
"""
Twilio CLI - SMS and voice operations
Send SMS and manage Twilio calls
"""
import sys
import os
from twilio.rest import Client

ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
FROM = os.getenv("TWILIO_FROM")

def send_sms(to, body):
    client = Client(ACCOUNT_SID, AUTH_TOKEN)
    message = client.messages.create(body=body, from_=FROM, to=to)
    print(f"SMS sent: {message.sid}")

def list_messages():
    client = Client(ACCOUNT_SID, AUTH_TOKEN)
    for msg in client.messages.list()[:20]:
        print(f"{msg.date_sent} {msg.to} {msg.body[:50]}")

def make_call(to, url):
    client = Client(ACCOUNT_SID, AUTH_TOKEN)
    call = client.calls.create(to=to, from_=FROM, url=url)
    print(f"Call initiated: {call.sid}")

def main():
    if not ACCOUNT_SID or not AUTH_TOKEN:
        print("Set TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, and TWILIO_FROM")
        sys.exit(1)
    
    if len(sys.argv) < 2:
        print("Usage: twilio <send-sms|list-messages|make-call> [args]")
        return
    
    cmd = sys.argv[1]
    if cmd == "send-sms" and len(sys.argv) > 3:
        send_sms(sys.argv[2], sys.argv[3])
    elif cmd == "list-messages":
        list_messages()
    elif cmd == "make-call" and len(sys.argv) > 3:
        make_call(sys.argv[2], sys.argv[3])

if __name__ == "__main__":
    main()
