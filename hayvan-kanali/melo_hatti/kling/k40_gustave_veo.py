"""Gustave uzun video Veo 3.1 Fast klipleri (25.12.2026). Kullanım: 21-gustave-timsah/veo içinde: python3 ../../melo_hatti/kling/k40_gustave_veo.py <ad>
Maliyet ≈0,15 $/sn (6 sn ≈0,9 $). Yatay 16:9, 1080p, sesli (doğa sesi; müzik/konuşma yok)."""
import json, subprocess, time, sys
API = "https://api.replicate.com/v1"
def req(url, data=None):
    a = ["curl", "-s", "-H", "Content-Type: application/json"]
    if data is not None:
        open("_istek.json", "w").write(json.dumps(data)); a += ["-X", "POST", "-d", "@_istek.json"]
    return json.loads(subprocess.run(a + [url], capture_output=True, text=True).stdout)
NEG = ("text, subtitles, letters, watermark, logo, black bars, music, speech, talking, cartoon, CGI look, people, person, human, human face, "
       "blood, wound, dead animal, carcass, goat, two crocodiles, crocodile inside the cage")
BASE = ("Cinematic real wildlife documentary footage, shot on a professional camera, natural light, shallow depth of field, "
        "Lake Tanganyika shore in Burundi, Africa: muddy brown river mouth, tall papyrus reeds, murky water. ")
J = {
 "kafes": "From the very first frame: early morning after a violent storm, thick low mist over the muddy river bank. "
          "A huge empty rectangular steel cage trap, about nine metres long, lies half sunk and tilted in the brown water among broken reeds; "
          "its heavy door hangs open, a torn rope sways from the bars, small waves slap against the metal. "
          "Slow dolly-in toward the cage. In the background, far out in the water, a long dark crocodile tail slowly slides under the surface and disappears, leaving ripples. "
          "No people anywhere. Eerie, quiet, mysterious mood. Sound: lapping water, dripping, distant birds, creaking metal. No music, no speech.",
}
ad = sys.argv[1]
inp = {"prompt": BASE + J[ad], "negative_prompt": NEG, "aspect_ratio": "16:9", "resolution": "1080p", "duration": 6, "generate_audio": True, "seed": 4001}
d = req(API + "/models/google/veo-3.1-fast/predictions", {"input": inp})
print("BASLADI", ad, d.get("id"), d.get("error") or d.get("detail"), flush=True)
while d.get("status") not in ("succeeded", "failed", "canceled"):
    time.sleep(10); d = req(API + "/predictions/" + d["id"])
print(d["status"], d.get("error"), flush=True)
if d["status"] == "succeeded":
    subprocess.run(["curl", "-sL", "-o", ad + ".mp4", d["output"]], check=True); print("INDI", ad)
