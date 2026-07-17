# Shqip! voice pack generator — natural Albanian neural voice (free)
# Runs anywhere with Python 3.8+, including Google Colab from an iPad:
#   1) new Colab notebook -> paste this whole file into one cell -> Run
#   2) it creates audio/*.mp3 for all 80 words and downloads shqip-audio.zip
#   3) unzip and upload the audio/ folder into your GitHub Pages repo, next to index.html
# Voices: "sq-AL-AnilaNeural" (female) or "sq-AL-IlirNeural" (male)

import subprocess, sys
try:
    import edge_tts
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "edge-tts"])
    import edge_tts

import asyncio, os

VOICE = "sq-AL-AnilaNeural"
RATE  = "-8%"          # a touch slower = clearer for learners

WORDS = [
 ("pershendetje", "Përshëndetje"),
 ("miremengjes", "Mirëmëngjes"),
 ("miredita", "Mirëdita"),
 ("mirembrema", "Mirëmbrëma"),
 ("naten-e-mire", "Natën e mirë"),
 ("mirupafshim", "Mirupafshim"),
 ("si-jeni", "Si jeni?"),
 ("si-je", "Si je?"),
 ("ckemi", "Ç'kemi?"),
 ("mire-faleminderit", "Mirë, faleminderit"),
 ("faleminderit", "Faleminderit"),
 ("ju-lutem", "Ju lutem"),
 ("ska-perse", "S'ka përse"),
 ("me-fal", "Më fal"),
 ("po", "Po"),
 ("jo", "Jo"),
 ("ne-rregull", "Në rregull"),
 ("urime", "Urime!"),
 ("gezuar", "Gëzuar!"),
 ("mire-se-vini", "Mirë se vini"),
 ("nje", "një"),
 ("dy", "dy"),
 ("tre", "tre"),
 ("kater", "katër"),
 ("pese", "pesë"),
 ("gjashte", "gjashtë"),
 ("shtate", "shtatë"),
 ("tete", "tetë"),
 ("nente", "nëntë"),
 ("dhjete", "dhjetë"),
 ("familja", "familja"),
 ("nena", "nëna"),
 ("babai", "babai"),
 ("motra", "motra"),
 ("vellai", "vëllai"),
 ("gjyshja", "gjyshja"),
 ("gjyshi", "gjyshi"),
 ("djali", "djali"),
 ("vajza", "vajza"),
 ("miku", "miku"),
 ("buka", "buka"),
 ("uji", "uji"),
 ("kafeja", "kafeja"),
 ("caji", "çaji"),
 ("qumeshti", "qumështi"),
 ("djathi", "djathi"),
 ("mishi", "mishi"),
 ("peshku", "peshku"),
 ("molla", "molla"),
 ("byreku", "byreku"),
 ("e-kuqe", "e kuqe"),
 ("blu", "blu"),
 ("e-verdhe", "e verdhë"),
 ("e-gjelber", "e gjelbër"),
 ("portokalli", "portokalli"),
 ("roze", "rozë"),
 ("e-bardhe", "e bardhë"),
 ("e-zeze", "e zezë"),
 ("kafe", "kafe"),
 ("vjollce", "vjollcë"),
 ("sot", "sot"),
 ("neser", "nesër"),
 ("dje", "dje"),
 ("tani", "tani"),
 ("dita", "dita"),
 ("nata", "nata"),
 ("java", "java"),
 ("e-hene", "e hënë"),
 ("e-shtune", "e shtunë"),
 ("e-diel", "e diel"),
 ("si-quhesh", "Si quhesh?"),
 ("une-quhem", "Unë quhem…"),
 ("nuk-kuptoj", "Nuk kuptoj"),
 ("flisni-anglisht", "Flisni anglisht?"),
 ("sa-kushton", "Sa kushton?"),
 ("ku-eshte", "Ku është…?"),
 ("me-ndihmo-te-lutem", "Më ndihmo, të lutem"),
 ("gezohem-qe-u-njohem", "Gëzohem që u njohëm"),
 ("te-dua", "Të dua"),
 ("shihemi-me-vone", "Shihemi më vonë")
]

async def main():
    os.makedirs("audio", exist_ok=True)
    for i,(name, text) in enumerate(WORDS,1):
        out = f"audio/{name}.mp3"
        if os.path.exists(out):
            print(f"[{i:2}/80] skip {out}"); continue
        await edge_tts.Communicate(text, VOICE, rate=RATE).save(out)
        print(f"[{i:2}/80] {text}  ->  {out}")
    print("Done — 80 clips in ./audio")

asyncio.run(main())

# --- Colab convenience: zip + download ---
try:
    import shutil
    from google.colab import files          # type: ignore
    shutil.make_archive("shqip-audio", "zip", ".", "audio")
    files.download("shqip-audio.zip")
except Exception:
    pass
