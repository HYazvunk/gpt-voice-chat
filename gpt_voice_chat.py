"""
GPT Sesli Sohbet - Mikrofonla konuşarak GPT ile sohbet etme uygulaması

Özellikler:
    - Mikrofondan ses kaydı alma
    - OpenAI Whisper ile sesi yazıya çevirme
    - GPT-3.5-Turbo ile yanıt üretme
    - Zararlı içerik filtreleme
    - Konuşma logları
"""

import os
import re
import uuid
import logging
from datetime import datetime

import sounddevice as sd
from scipy.io.wavfile import write
from openai import OpenAI
from dotenv import load_dotenv

# Ayarlar
DURATION = 5      # kayit suresi (saniye)
FS = 44100        # ornekleme frekansi
BANNED_WORDS = ["zararlı"]

# Log ayarlari
now = datetime.now().strftime("%Y%m%d_%H%M%S")
log_file = f"logs/konusma_{now}.log"
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(log_file, encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# OpenAI istemcisi
load_dotenv()
client = OpenAI()


def filter_bad_words(text):
    """Zararli kelimeleri filtreler."""
    filtered_text = text
    for word in BANNED_WORDS:
        pattern = rf"\b{word}\b"
        if re.search(pattern, text, flags=re.IGNORECASE):
            logger.warning(f"Zararli kelime tespit edildi: {word}")
        filtered_text = re.sub(pattern, "***", filtered_text, flags=re.IGNORECASE)
    return filtered_text


def record_audio(filename="recorded.wav", duration=DURATION):
    """Mikrofondan ses kaydeder."""
    logger.info("Mikrofondan ses kaydi baslatildi")
    recording = sd.rec(int(duration * FS), samplerate=FS, channels=1)
    sd.wait()
    write(filename, FS, recording)
    logger.info(f"Ses kaydi tamamlandi: {filename}")


def transcribe_with_whisper(audio_path):
    """Ses dosyasini Whisper ile yaziya cevirir."""
    logger.info("Whisper ile ses yaziya cevriliyor")
    with open(audio_path, "rb") as audio_file:
        transcript = client.audio.transcriptions.create(
            model="whisper-1",
            file=audio_file,
            language="tr"
        )
    return transcript.text


def get_gpt_response(messages):
    """GPT'den yanit alir."""
    logger.info("GPT yanit uretiyor")
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=messages
    )
    return response.choices[0].message.content


def main():
    """Ana fonksiyon."""
    logger.info("=== GPT Sesli Chatbot Basladi ===")
    logger.info(f"Log dosyasi: {log_file}")

    messages = [
        {"role": "system", "content": "Sen yardımserver bir sesli asistansın, konuşmalara uygun cevap ver."}
    ]

    uid = str(uuid.uuid4())
    audio_file = f"temp_{uid}.wav"

    try:
        record_audio(audio_file, DURATION)
        question = transcribe_with_whisper(audio_file)
        logger.info(f"Kullanici: {question}")

        filtered_question = filter_bad_words(question)
        if filtered_question != question:
            logger.info(f"Kullanici (filtreli): {filtered_question}")

        if "çık" in filtered_question.lower():
            logger.info("Cikis komutu algilandi")
            return

        messages.append({"role": "user", "content": filtered_question})
        answer = get_gpt_response(messages)
        logger.info(f"GPT: {answer}")

    finally:
        if os.path.exists(audio_file):
            os.remove(audio_file)

    logger.info("=== GPT Sesli Chatbot Bitti ===")


if __name__ == "__main__":
    main()
