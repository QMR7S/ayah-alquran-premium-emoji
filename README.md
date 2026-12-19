# Ayah Al-Quran Premium Emoji

A 190-piece static Telegram custom emoji collection inspired by the supplied Ayah Al-Quran app screenshots.

## Visual identity
- Warm ivory / parchment backgrounds
- Antique gold and dark walnut linework
- Emerald, muted blue and terracotta accents
- Islamic motifs: Mushaf, crescent, mosque, tasbih, prayer, lanterns and interface symbols

## Output
- `assets/webp/`: 190 Telegram-ready 100x100 WEBP emoji with transparency.
- `assets/svg/`: editable vector source for every emoji.
- `manifest.json`: ordered inventory, category, Arabic category label and suggested association.
- `docs/contact-sheet.jpg`: overview sheet.
- `tools/validate_pack.py`: verifies count, dimensions and file readability.
- `tools/build_pack.py`: rebuilds WEBP files from SVG sources.

## Telegram requirements
Telegram's official sticker documentation specifies 100x100 px PNG or WEBP for static custom emoji. A custom emoji set can contain up to 200 emoji; this collection contains 190.

## Publish (recommended: official @Stickers)
1. Open the verified `@Stickers` bot in Telegram.
2. Send `/newemojipack`.
3. Choose **Static**.
4. Set the title: `Ayah Al-Quran | Premium Emoji`.
5. Upload files from `assets/webp/` in numerical order, one by one, and associate each with a relevant standard emoji.
6. Publish and choose a unique short name, for example `AyahAlQuranPremium`.
7. Keep the resulting `https://t.me/addemoji/<short_name>` link.

The official @Stickers workflow is user-driven. This project does not ask for your Telegram login code, session file, or password.

## GitHub
```bash
git init
git add .
git commit -m "Create Ayah Al-Quran premium emoji pack"
gh repo create ayah-alquran-premium-emoji --public --source=. --remote=origin --push
```
Or create an empty repository on GitHub, then:
```bash
git remote add origin https://github.com/USERNAME/ayah-alquran-premium-emoji.git
git branch -M main
git push -u origin main
```

## Termux
```bash
pkg update -y
pkg install -y git python
termux-setup-storage
git clone https://github.com/USERNAME/ayah-alquran-premium-emoji.git
cd ayah-alquran-premium-emoji
python tools/validate_pack.py
```
To rebuild the WEBP exports (requires CairoSVG and Pillow):
```bash
python -m pip install --upgrade pip
python -m pip install cairosvg pillow
python tools/build_pack.py
python tools/validate_pack.py
```

## Notes
- 190 is intentionally below Telegram's 200-item custom emoji set limit.
- Static emoji are ready for @Stickers; SVG files are editable masters, not upload files.
- This is a first production-ready visual system generated from the supplied visual direction. Review the contact sheet and request any icon-specific changes before publishing.
