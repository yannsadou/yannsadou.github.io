"""Generate the photography portfolio from album manifests and published images."""
from html import escape
import json
from urllib.parse import quote

from PIL import Image

FORMATS = {".webp", ".jpeg", ".jpg", ".png", ".avif"}

def albums_in(root):
    albums = []
    for metadata in sorted((root / "albums").glob("*/album.json"), reverse=True):
        folder = metadata.parent
        obj = json.loads(metadata.read_text(encoding="utf-8"))
        if obj.get("category", "Travel") not in {"Travel", "Astrophotography"}:
            raise ValueError(f"{folder.name}: category must be Travel or Astrophotography")
        files = sorted(p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in FORMATS)
        if not files:
            raise ValueError(f"{folder.name}: add photographs to the album folder")
        by_name = {file.name: file for file in files}
        if obj["cover"] not in by_name:
            raise ValueError(f"{folder.name}: cover must name an image in the album")
        position = obj.get("cover_position", [50, 50])
        if (not isinstance(position, list) or len(position) != 2 or
            any(type(value) is not int or not 0 <= value <= 100 for value in position)):
            raise ValueError(f"{folder.name}: cover_position must contain two integer percentages")
        if "position" in obj and type(obj["position"]) is not int:
            raise ValueError(f"{folder.name}: position must be an integer")
        if "order" in obj:
            order = obj["order"]
            if len(order) != len(set(order)) or any(name not in by_name for name in order):
                raise ValueError(f"{folder.name}: order must contain unique image filenames from this folder")
            files = [by_name[name] for name in order] + [path for path in files if path.name not in order]
        albums.append((folder, obj, files, by_name[obj["cover"]]))
    albums.sort(key=lambda album: str(album[1].get("date", "")), reverse=True)
    return sorted(albums, key=lambda album: album[1].get("position", float("inf")))

def url(root, path):
    return quote(path.relative_to(root).as_posix(), safe="/")

def photo(root, path, alt, size, cover_position=None):
    with Image.open(path) as im:
        width, height = im.size
    small = path.parent / "thumbs" / (path.stem + ".webp")
    href = url(root, path)
    srcset = ""
    if small.is_file():
        with Image.open(small) as im:
            small_width = im.width
        if small_width < width:
            srcset = f' srcset="{url(root, small)} {small_width}w, {href} {width}w" sizes="{size}"'
    style = ""
    if cover_position:
        x, y = cover_position
        style = f' style="object-position:{x}% {y}%"'
    return (
        f'<img src="{href}"{srcset}{style} width="{width}" height="{height}" '
        f'alt="{escape(alt, quote=True)}" loading="lazy" decoding="async">'
    )

def photo_count(number):
    return f"{number} photograph" + ("s" if number != 1 else "")

def card_markup(root, folder, obj, files, cover, single_astro=False):
    slug = escape(folder.name, quote=True)
    title = escape(obj["title"], quote=True)
    layout = " album-card--astro" if single_astro else ""
    cover_size = "(max-width: 660px) calc(100vw - 32px), (max-width: 1250px) 48vw, 595px"
    image = photo(root, cover, "", cover_size, obj.get("cover_position"))
    description = obj.get("description", "")
    intro = f'<span class="album-card-intro">{escape(description)}</span>' if single_astro and description else ""
    return f'''<a class="album-card{layout}" id="album-card-{slug}" href="#album-{slug}">
      <span class="album-card-image">{image}</span>
      <span class="album-card-copy">
        <span class="album-card-title">{title}</span>
        {intro}
        <span class="album-card-count">{photo_count(len(files))}</span>
      </span>
      <span class="album-card-arrow" aria-hidden="true">↗</span>
    </a>'''

def album_markup(root, folder, obj, files, cover):
    slug = escape(folder.name, quote=True)
    title = escape(obj["title"], quote=True)
    meta = escape(" · ".join(str(obj[key]) for key in ("location", "date") if obj.get(key)), quote=True)
    captions = obj.get("captions", {})
    description = escape(obj.get("description", ""), quote=True)
    group = f"album-{slug}"
    back = f"album-card-{slug}" if obj.get("listed", True) else "albums"
    gallery = []
    for index, file in enumerate(files, 1):
        caption = escape(captions.get(file.name, ""), quote=True)
        alt = captions.get(file.name) or obj["title"] + f", photograph {index}"
        with Image.open(file) as im:
            is_landscape = im.width > im.height
        frame = "photo-frame photo-frame--wide" if is_landscape else "photo-frame"
        size = (
            "(max-width: 660px) calc(100vw - 32px), (max-width: 1250px) 48vw, 595px" if is_landscape
            else "(max-width: 660px) 46vw, (max-width: 1250px) 24vw, 294px"
        )
        href = url(root, file)
        gallery.append(f'''<div class="{frame}">
          <a class="photo-tile" href="{href}" data-gallery="{group}" data-lightbox="{href}" data-caption="{caption}"
            aria-label="View {escape(alt, quote=True)}">{photo(root, file, alt, size)}</a>
        </div>''')
    return f'''<section class="photo-reader" id="{group}" tabindex="-1" aria-labelledby="{group}-title">
      <header class="photo-reader-head">
        <div>
          <p class="photo-reader-meta">{meta + " · " if meta else ""}{photo_count(len(files))}</p>
          <h3 id="{group}-title">{title}</h3>
          {f'<p class="photo-reader-intro">{description}</p>' if description else ""}
        </div>
        <a class="album-return" href="#{back}"><span aria-hidden="true">×</span> Close album</a>
      </header>
      <div class="photo-grid">{''.join(gallery)}</div>
      <a class="album-return album-return--bottom" href="#{back}"><span aria-hidden="true">↑</span> Back to albums</a>
    </section>'''

def photography_page(root):
    albums = albums_in(root)
    groups = []
    for title, category, anchor in (
        ("Travel albums", "Travel", "albums"),
        ("Astrophotography", "Astrophotography", "astro"),
    ):
        group = [album for album in albums if album[1].get("category", "Travel") == category]
        visible = [album for album in group if album[1].get("listed", True)]
        cards = "".join(card_markup(root, *album, single_astro=(anchor == "astro" and len(visible) == 1)) for album in visible)
        readers = "".join(album_markup(root, *album) for album in group)
        body = f'<div class="album-cards">{cards}</div>' if cards else '<p>More photographs to come.</p>'
        groups.append(f'''<section class="photos-section" id="{anchor}" aria-labelledby="{anchor}-title">
          <div class="wrap"><h2 id="{anchor}-title">{title}</h2>{body}{readers}</div>
        </section>''')
    return '''<section class="photography-hero" aria-labelledby="photography-title">
      <div class="wrap photography-hero-layout">
        <div class="photography-hero-copy">
          <h1 id="photography-title">Photography</h1>
          <p class="photography-hero-lede">From the road to the night sky.</p>
          <p class="photography-hero-intro">The pictures I bring home from trips, and a few from nights spent looking up.</p>
          <nav class="photo-jumps" aria-label="Photography collections">
            <a href="#albums">Travel albums <span aria-hidden="true">↓</span></a>
            <a href="#astro">Astrophotography <span aria-hidden="true">↓</span></a>
          </nav>
        </div>
        <figure class="photography-hero-figure">
          <img class="photography-cover" src="assets/media/photography-moon.webp" width="1100" height="1100"
            srcset="assets/media/photography-moon-small.webp 580w, assets/media/photography-moon.webp 1100w"
            sizes="(max-width: 660px) 72vw, (max-width: 1250px) 48vw, 590px"
            alt="A close-up of the Moon against a black sky" fetchpriority="high">
          <figcaption><a href="#album-night-sky">The Moon <span aria-hidden="true">↗</span></a></figcaption>
        </figure>
      </div>
    </section>''' + "".join(groups)
