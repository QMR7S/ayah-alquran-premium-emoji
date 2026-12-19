from pathlib import Path
import cairosvg
from PIL import Image
import io
root=Path(__file__).resolve().parents[1]
src=root/"assets"/"svg"
out=root/"assets"/"webp"
out.mkdir(parents=True,exist_ok=True)
files=sorted(src.glob("*.svg"))
for p in files:
    png=cairosvg.svg2png(url=str(p),output_width=400,output_height=400)
    im=Image.open(io.BytesIO(png)).convert("RGBA").resize((100,100),Image.Resampling.LANCZOS)
    im.save(out/(p.stem+".webp"),"WEBP",lossless=True,method=6)
print(f"Built {len(files)} WEBP files.")
