# Shqip! — deploy notes

1. Upload everything in this folder to a GitHub repo (keep the `icons/` folder), then Settings → Pages → deploy from main.
2. On iPhone/iPad: open the site in Safari → Share → **Add to Home Screen**. It installs with the eagle icon and works fully offline.
3. **Natural Albanian voice (optional, recommended):** run `gen_audio.py` once — easiest in Google Colab from the iPad (paste into one cell, run, download the zip). Upload the resulting `audio/` folder next to `index.html`. The app auto-detects it; without it, speech falls back to your device's voices.
4. The `splash/` folder gives the app a branded launch screen. iOS snapshots it when you add to home screen — so after deploying, remove and re-add the icon once to see it.
5. Backdrops (🌊 Riviera / 🦅 Kuq e Zi / ⛰️ Bjeshkët) are on the home screen and remembered per device.
