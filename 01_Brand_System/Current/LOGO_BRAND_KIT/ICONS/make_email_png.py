"""F6, finding 6.14. PNG copies of the 24 icons for email (many email apps do not show SVG).
48 x 48 pixels, shown at 24 px (2x), Tidal ink #051C1F on a clear background, drawn by Chrome from svg/ce-icon-<name>.svg.
Run from anywhere:  python3 ICONS/make_email_png.py   (needs Google Chrome)"""
import re, subprocess, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
(HERE / "png").mkdir(exist_ok=True)
n = 0
with tempfile.TemporaryDirectory() as tmp:
    for svg in sorted((HERE / "svg").glob("ce-icon-*.svg")):
        text = re.sub(r"<!--.*?-->", "", svg.read_text(), flags=re.S).replace('width="24" height="24"', 'width="48" height="48"', 1)
        page = Path(tmp) / "i.html"
        page.write_text(f'<!doctype html><meta charset=utf-8><style>html,body{{margin:0;background:transparent;color:#051C1F}}svg{{display:block}}</style>{text}')
        out = HERE / "png" / f"{svg.stem}-24px@2x.png"
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--default-background-color=00000000",
                        "--force-device-scale-factor=1", "--window-size=48,48", f"--screenshot={out}", f"file://{page}"],
                       check=True, capture_output=True)
        n += 1
print("wrote", n, "png files")
