import json, subprocess, urllib.request, time, sys
METIN = ("Türkiye'nin en büyük kara yırtıcısı, köyünün kıyısında dolaşıyor olabilir. "
 "Karşılaşırsan kaçmalı mısın? "
 "Erkek boz ayının ortalama ağırlığı yüz elli ile iki yüz elli kilo. "
 "Türkiye'de altı yüz kiloya varan erkeklerden bile söz ediliyor. "
 "Bir Türk derlemesi, ayının at kadar hızlı koşabildiğini de yazıyor. "
 "Bu yarışı baştan kazanmak kolay görünmüyor. "
 "Ayının köye inmek için üç yolu var.")
BEL = "Turkish wildlife documentary narrator, deep low voice, tense and suspenseful, short dramatic pauses, native Istanbul Turkish accent"
ADAY = {
 "1": ("google/gemini-3.8-flash-tts", {"text": METIN, "voice": "Charon", "style": "Warm, natural Turkish documentary narrator, calm storytelling pace, native Istanbul Turkish accent", "output_format": "wav"}),
 "2": ("google/gemini-3.8-flash-tts", {"text": METIN, "voice": "Charon", "style": BEL, "output_format": "wav"}),
 "3": ("google/gemini-3.8-flash-tts", {"text": METIN, "voice": "Algenib", "style": BEL, "output_format": "wav"}),
 "4": ("google/gemini-3.8-flash-tts", {"text": METIN, "voice": "Orus", "style": BEL, "output_format": "wav"}),
 "5": ("elevenlabs/v3", {"prompt": METIN, "voice": "Clyde", "language_code": "tr", "stability": 0.5}),
 "6": ("minimax/speech-2.8-hd", {"text": METIN, "voice_id": "English_Deep-VoicedGentleman", "language_boost": "Turkish", "emotion": "calm", "audio_format": "mp3"}),

 "13": ("minimax/speech-2.8-hd", {"text": METIN, "voice_id": "Turkish_Trustworthyman", "language_boost": "Turkish", "emotion": "calm", "audio_format": "mp3"}),
 "14": ("minimax/speech-2.8-hd", {"text": METIN, "voice_id": "Turkish_CalmWoman", "language_boost": "Turkish", "emotion": "calm", "audio_format": "mp3"}),
 "15": ("google/gemini-3.8-flash-tts", {"text": METIN, "voice": "Enceladus", "style": BEL, "output_format": "wav"}),
 "16": ("google/gemini-3.8-flash-tts", {"text": METIN, "voice": "Iapetus", "style": BEL, "output_format": "wav"}),
 "17": ("google/gemini-3.8-flash-tts", {"text": METIN, "voice": "Rasalgethi", "style": BEL, "output_format": "wav"}),
 "18": ("google/gemini-3.8-flash-tts", {"text": METIN, "voice": "Algenib", "style": "Turkish nature documentary narrator, like a famous TV documentary voice, deep, warm, slow and confident, natural breathing, native Istanbul Turkish", "output_format": "wav"}),
 "19": ("elevenlabs/v3", {"prompt": METIN, "voice": "Roger", "language_code": "tr", "stability": 0.5}),
 "20": ("elevenlabs/v3", {"prompt": METIN, "voice": "Bradford", "language_code": "tr", "stability": 0.5}),
}
def curl(*a):
    return json.loads(subprocess.run(["curl","-sS","-m","300",*a],capture_output=True,text=True).stdout)
def calistir(model, girdi):
    p = curl("-X","POST",f"https://api.replicate.com/v1/models/{model}/predictions","-H","Content-Type: application/json","-H","Prefer: wait","-d",json.dumps({"input": girdi}))
    if "status" not in p: return {"status":"failed","error":p,"output":None}
    while p["status"] not in ("succeeded", "failed", "canceled"):
        time.sleep(3); p = curl(f"https://api.replicate.com/v1/predictions/{p['id']}")
    return p
for no in sys.argv[1:] or ADAY:
    model, girdi = ADAY[no]
    try:
        p = calistir(model, girdi)
        out = p["output"] if isinstance(p["output"], str) else p["output"][0] if p["output"] else None
        print(no, model, p["status"], p.get("error"))
        if out:
            subprocess.run(["curl","-sS","-m","300","-o",f"ham_{no}",out],check=True)
            subprocess.run(["ffmpeg","-loglevel","error","-y","-i",f"ham_{no}","-af","loudnorm=I=-16","-b:a","128k",f"Ses_{no}.mp3"], check=True)
    except Exception as e:
        print(no, "HATA", e)
