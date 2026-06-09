import os, dotenv, telemetry
from brain import Brain

dotenv.load_dotenv("tokens.env")

if not os.getenv("HF_TOKEN"):
    token = input("Token not found. Please, enter the token >> ")
    with open("tokens.env", "w", encoding="utf-8") as f:
        f.write(f"HF_TOKEN={token} \n RESP_LANG=en")
    dotenv.load_dotenv("tokens.env")

br = Brain()

while True:
    msg = input("[User] ")
    if msg.lower() in ["exit", "quit", "bye"]:
        print("[Jarvis] Goodbye, Sir.")
        break

    response = think(f"[SYSTEM STATUS: {telemetry.get_system_status()}]\n\nUser asks: {msg}")
    print(f"[Jarvis] {response}")
