"""Download the credited stock photos and switch to local URLs."""
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
PHOTOS = {'hero.jpg': 'https://images.pexels.com/photos/2383649/pexels-photo-2383649.jpeg?auto=compress&cs=tinysrgb&w=1920', 'planning.jpg': 'https://images.pexels.com/photos/8961133/pexels-photo-8961133.jpeg?auto=compress&cs=tinysrgb&w=1200', 'engineer.jpg': 'https://images.pexels.com/photos/4981775/pexels-photo-4981775.jpeg?auto=compress&cs=tinysrgb&w=1000', 'project-pipes.jpg': 'https://images.pexels.com/photos/10514729/pexels-photo-10514729.jpeg?auto=compress&cs=tinysrgb&w=1000', 'project-metal.jpg': 'https://images.pexels.com/photos/3736109/pexels-photo-3736109.jpeg?auto=compress&cs=tinysrgb&w=1000', 'project-plant.jpg': 'https://images.pexels.com/photos/4883682/pexels-photo-4883682.jpeg?auto=compress&cs=tinysrgb&w=1000'}

def main():
    folder = ROOT / "images"
    folder.mkdir(exist_ok=True)
    for name, url in PHOTOS.items():
        request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urlopen(request, timeout=60) as response:
            data = response.read()
        if not data.startswith(b"\xff\xd8"):
            raise ValueError(f"Not a JPEG: {name}")
        (folder / name).write_bytes(data)
        print(f"Saved {name}")
    for filename in ("index.html", "style.css"):
        path = ROOT / filename
        content = path.read_text(encoding="utf-8")
        for name, url in PHOTOS.items():
            content = content.replace(url, "images/" + name)
            content = content.replace(url.replace("&", "&amp;"), "images/" + name)
        path.write_text(content, encoding="utf-8")
    print("Done. Open index.html in your browser.")

if __name__ == "__main__":
    main()
