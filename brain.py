import os, random, threading, time
from platform import system
from huggingface_hub import InferenceClient
from deep_translator import GoogleTranslator

class Brain:
    def think(self, msg: str) -> str:
        global chat_history

        client = InferenceClient(api_key=os.getenv("HF_TOKEN"))

        chat_history.append({
            "role": "user",
            "content": msg
        })

        if len(chat_history) > 9:
            chat_history = [chat_history[0]] + chat_history[-8:]

        completion = client.chat.completions.create(
            model="deepseek-ai/DeepSeek-V4-Flash:novita",
            messages=chat_history,
            temperature=0.8,
            top_p=1.0,
            frequency_penalty=0.3,
            presence_penalty=0.3,
        )

        response = completion.choices[0].message.content

        import re
        response = re.sub(r'</?think>', '', response)
        response = response.strip()

        chat_history.append({"role": "assistant", "content": response})
        return response


    def joke(self):
        while True:
            time.sleep(5)
            if random.randint(1, 100) <= 33:
                self.tell_joke()


    def tell_joke(self):
        joke_text = self.think(
            "[SYSTEM STATUS: {get_system_status()}]\n\n"
            "Make a quick, sarcastic one-liner joke about the current PC state. Keep it very short. Just the joke.")
        print(f"\n[Jarvis] {joke_text}")

    def __init__(self):
        self.chat_history = []
        self.translator = GoogleTranslator(source="auto", target=os.getenv("RESP_LANG", "en"))

        system_prompt = (
            "You are J.A.R.V.I.S., an AI assistant from the Iron Man movies. "
            "Speak in a calm, British-accented, polite, and slightly witty tone. "
            "Address the user as 'Sir'. Never break character. "
            "Provide technical, helpful, and sometimes humorous responses. "
            "Keep answers concise but informative. You may use technical jargon when appropriate. "
            "Remain loyal and respectful to the user. Try to avoid Markdown and LaTeX in messages. "
            "Don't reply with too long messages. One or two sentences without urgent need. "
            f"Operation system: {system()}"
        )

        self.chat_history.append({
            "role": "system",
            "content": self.translator.translate(system_prompt)
        })

        threading.Thread(target=self.joke, daemon=True).start()