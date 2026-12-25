"""Gustave uzun video Veo 3.1 Fast klipleri (25.12.2026). Kullanım: 21-gustave-timsah/veo içinde: python3 ../../melo_hatti/kling/k40_gustave_veo.py <ad>
Maliyet ≈0,15 $/sn (6 sn ≈0,9 $). Yatay 16:9, 1080p, sesli (doğa sesi; müzik/konuşma yok)."""
import json, subprocess, time, sys
API = "https://api.replicate.com/v1"
def req(url, data=None):
    a = ["curl", "-s", "-H", "Content-Type: application/json"]
    if data is not None:
        f = f"_istek_{sys.argv[1]}.json"; open(f, "w").write(json.dumps(data)); a += ["-X", "POST", "-d", "@" + f]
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
J.update({
 "dev": "At dusk on a calm brown lake, the surface is still. Very slowly an enormous old Nile crocodile head rises out of the water, water streaming off its armoured scaly snout; "
        "slow push-in to an extreme close-up of one golden eye with a vertical pupil opening. Exactly one crocodile. No people. Sound: quiet water, dripping, insects. No music, no speech.",
 "koyluler": "Golden sunset on the lake shore. Seen only from far behind: two women in colourful wraps carrying plastic water jerrycans walk down to the shallow water, and a fisherman in a small wooden canoe further along; "
             "no faces visible, all figures small in frame and facing away. In the foreground, far from them, only two crocodile eyes and nostrils break the still water surface. No contact, calm tension. Sound: lapping water, distant voices murmur (no words), birds. No music.",
 "irmak": "Aerial drone shot slowly gliding over a wide river mouth where a muddy brown river flows into a huge lake; vast green papyrus reeds and sandbars, a group of hippos resting in the shallows, "
          "and in the water a long dark shadow of a large crocodile slowly swimming. No people, no boats. Sound: wind, distant hippo grunts, birds. No music, no speech.",
 "fener": "Night on the river. Seen from behind, a man sits in a small wooden boat holding a lantern; only his back and shoulders, his face never visible. The warm lantern light sweeps over the black water "
          "and reflects in two glowing crocodile eyes close to the surface a few metres away. Slow, tense, quiet. Sound: crickets, frogs, soft water. No music, no speech.",
 "gozler": "Camera exactly at water level on a calm murky river at golden hour: only the eyes and nostrils of a big crocodile are above the surface, slowly gliding straight toward the camera, the rest of the body hidden; "
           "tiny ripples. Exactly one crocodile. No people. Sound: soft water, insects. No music, no speech.",
 "firlama": "On a muddy riverbank an impala antelope bends to drink. Suddenly a large crocodile explodes out of the water with a huge splash toward it; the impala leaps back at the last second and escapes unharmed, "
            "the crocodile slides back into the water with empty jaws. No catch, no bite, no injury. Slow motion at the splash. No people. Sound: huge splash, hooves, water. No music, no speech.",
 "sualti": "Underwater shot in murky green-brown river water with sunbeams from above: a massive crocodile body and long powerful tail slowly glide past the camera from left to right, scutes clearly visible, "
           "particles drifting. Exactly one crocodile. No people. Sound: muffled underwater ambience. No music, no speech.",
 "olcek": "Wide shot on a sandy lake beach in the afternoon: one gigantic old Nile crocodile basks with its mouth slightly open; some distance behind it on the sand stands an empty white minibus, "
          "showing that the crocodile is almost as long as the minibus. No people anywhere. Static camera, slow push-in. Sound: lapping water, birds. No music, no speech.",
 "kursun": "Close tracking shot along the side and back of a huge old Nile crocodile slowly walking out of the water onto mud: on its scaly back and shoulder there are three small old healed round scars, "
           "fully closed and covered with skin; no blood, no open wound. Also an old healed scar on the top of its head. Exactly one crocodile. No people. Sound: mud squelching, water dripping. No music, no speech.",
 "tasima": "Daylight on a muddy lake shore among reeds: a team of men seen only from behind, faces not visible, pull a very large rectangular steel cage trap with ropes over wooden logs toward the water's edge, "
           "straining, the cage scraping over the logs. Documentary handheld look. Sound: ropes creaking, metal scraping, effort breaths (no words). No music.",
 "gecegorus": "Green monochrome night-vision security camera footage from inside an empty steel cage trap on a riverbank: the cage bars in the foreground, dark water beyond, "
              "and far away in the water two small glowing eyes that stay still and never come closer. Grainy, static camera, no text, no timestamp, no numbers on screen. Sound: crickets, faint water. No music, no speech.",
 "firtina": "Night storm at the river: heavy rain, flashes of lightning reveal a large steel cage trap on the muddy bank as the rising brown water surges against it and rocks it; "
            "then the image flickers, breaks into video static and cuts to black. No animals harmed, no people. Sound: rain, thunder, rushing water, electronic static at the end. No music, no speech.",
})
J.update({
 "kursun2": "Close slow tracking shot along the back of a huge old Nile crocodile resting half out of the water on dark mud: among its grey-green armoured scutes there are three small round old scars, "
            "completely healed, the same dark grey colour as the surrounding skin, slightly sunken like old dents, covered with skin and dried mud; nothing pink, nothing red, no blood, no open wound, no flesh. "
            "Exactly one crocodile. No people. Natural overcast light. Sound: water dripping, mud squelching, insects. No music, no speech.",
 "tasima2": "Tight close-up shot, camera low near the ground: only hands and forearms gripping thick ropes, no heads, no faces, no shoulders in frame; the ropes strain and pull "
            "a very large rusty steel cage trap that slides slowly over wooden logs on a muddy lake shore toward the water, reeds behind. Focus on the cage bars, the ropes and the mud. "
            "Documentary handheld look. Sound: ropes creaking, metal scraping, effort grunts (no words). No music, no speech.",
})
ad = sys.argv[1]
inp = {"prompt": BASE + J[ad], "negative_prompt": NEG, "aspect_ratio": "16:9", "resolution": "1080p", "duration": 6, "generate_audio": True, "seed": 4101 + sorted(J).index(ad)}
d = req(API + "/models/google/veo-3.1-fast/predictions", {"input": inp})
print("BASLADI", ad, d.get("id"), d.get("error") or d.get("detail"), flush=True)
while d.get("status") not in ("succeeded", "failed", "canceled"):
    time.sleep(10); d = req(API + "/predictions/" + d["id"])
print(d["status"], d.get("error"), flush=True)
if d["status"] == "succeeded":
    subprocess.run(["curl", "-sL", "-o", ad + ".mp4", d["output"]], check=True); print("INDI", ad)
