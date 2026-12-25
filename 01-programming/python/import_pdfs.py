"""Download unchanged official CS50P slides and switch README to local links."""
from pathlib import Path
from urllib.request import urlopen

root = Path(__file__).resolve().parent
folder = root / "pdfs"
folder.mkdir(exist_ok=True)
readme = root / "README.md"
text = readme.read_text(encoding="utf-8")
for week in range(10):
    url = f"https://cdn.cs50.net/python/2022/x/lectures/{week}/lecture{week}.pdf"
    with urlopen(url, timeout=60) as response:
        data = response.read()
    if not data.startswith(b"%PDF-"):
        raise ValueError(f"Week {week}: response is not a PDF")
    name = f"week-{week:02d}.pdf"
    (folder / name).write_bytes(data)
    text = text.replace(f"({url}) (temporary direct link until local copy is imported)", f"(pdfs/{name})")
    print(f"Saved {name}")
readme.write_text(text, encoding="utf-8")
