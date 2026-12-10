"""OG image + touch icon for Merch, drawn in code. No brand marks."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MERCH_OUT", "/home/claude/merch")
T = lambda n, s: ImageFont.truetype(f"{H}/ttf/{n}.ttf", s)
FONT = "anton-latin-400-normal"
W, Hh = 1200, 630
BG, INK, HI, MUTED = (16, 18, 16), (242, 242, 236), (255, 75, 43), (160, 160, 150)
im = Image.new("RGB", (W, Hh), BG); d = ImageDraw.Draw(im)

d.polygon([(870,90),(820,120),(790,180),(830,200),(860,170),(860,520),(1110,520),(1110,170),(1140,200),(1180,180),(1150,120),(1100,90),(1060,105),(985,120),(910,105)],fill=(32,32,32))
d.rectangle([905,230,1065,330],fill=HI)
d.text((915,250),"TOUR",font=T(FONT,60),fill=BG)

n_src = sys.argv[1] if len(sys.argv) > 1 else ""
d.text((60, 92), "COLD.FYI DEEP DIVE NO. 19", font=T("ibm-plex-mono-latin-600-normal", 20), fill=MUTED)
d.text((56, 125), "THE", font=T(FONT, 130), fill=INK)
d.text((56, 125 + int(130 * 1.05)), "MERCH", font=T(FONT, 130), fill=HI)
d.text((60, 412), "The band t-shirt economy: the table, the cut,", font=T("source-serif-4-latin-400-italic", 30), fill=INK)
d.text((60, 452), "the bootlegs, the vintage and the shenanigans.", font=T("source-serif-4-latin-400-italic", 30), fill=INK)
d.text((60, 530), "MERCH.COLD.FYI" + (f"  ·  {n_src} SOURCES" if n_src else ""), font=T("ibm-plex-mono-latin-600-normal", 20), fill=MUTED)
d.rectangle([0, Hh - 6, W, Hh], fill=HI)
im.save(f"{OUT}/og.png", optimize=True)
ic = Image.new("RGB", (180, 180), BG); di = ImageDraw.Draw(ic)
di.text((22, 40), "M", font=T(FONT, 100), fill=HI)
ic.save(f"{OUT}/apple-touch-icon.png")
print("og ok")
