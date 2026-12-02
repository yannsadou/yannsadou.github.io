# Yann Sadou · Portfolio V6

V6 uses the multi-page V4 site. Open `index.html` to preview it locally. The rotating Moon, photo albums, research video, and figures are bundled, so local preview works offline. The letterbox needs a Formspree account and an internet connection when sending.

## Publish to the existing GitHub Pages site

1. Extract the archive and open its inner folder.
2. In GitHub Desktop, open your existing `yannsadou.github.io` repository and choose **Repository → Show in Finder**. Copy the **contents** of the V6 folder to the publishing folder. For the standard Pages root setup, `index.html` and `.nojekyll` go directly beside the repository’s `.git` folder. Keep `.git` and any other repository settings you need. If the letterbox has already been configured, keep your current `assets/letterbox-config.js`.
3. Review the changes, commit them on the branch named under **Settings → Pages**, and push. When the Pages deployment finishes, check **https://yannsadou.github.io/index.html** and open the Photography and LUNA-AEGIS links.

See [GitHub Pages publishing-source documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site). The ZIP does not contain a Git checkout or credentials.

## Turn on the adventurer’s letterbox

1. In [Formspree](https://formspree.io/), create a form named **Adventurer’s letterbox** and connect the recipient email you want. Enable the provider's spam protection and notifications in its dashboard.
2. Copy the last part of the public form endpoint. If the endpoint is `https://formspree.io/f/abcdefgh`, the ID is `abcdefgh`. Put only that ID in `assets/letterbox-config.js`:
   ```js
   window.YANN_LETTERBOX = { formId: "abcdefgh" };
   ```
3. Include that file in your deployment. Post a short test note from the live URL and check the Formspree inbox and your mail. Submitting on the live site is recommended if the provider limits the form to your domain.

The letterbox has a single required message field and a hidden spam trap. It keeps notes on screen if delivery fails and shows a confirmation after the form service accepts the post. Visitors need no name or email. Formspree processes the message and may process technical metadata. The recipient address and any private credentials belong in the provider dashboard. An empty ID leaves the form visibly inactive.

## Add a photography album

The photography page has separate Travel and Astrophotography sections, a cover for each album, direct links, and a keyboard-friendly full-size viewer. The featured albums are United States, Hong Kong, Italy, France and The Night Sky. Each album links directly to its gallery. The viewer supports arrow keys and swiping.

### Import a folder

Open Terminal in the extracted V6 folder. With Python 3 and Pillow installed, pass your trip folder to the importer and give the exact filename of your chosen cover:

```bash
python3 -m pip install Pillow
python3 tools/new_album.py "/path/to/Dolomites photos" \
  --title "The Dolomites" --location "Italy" --date 2026-07-14 \
  --cover "IMG_0421.jpg" --description "A few days above the tree line."
```

Add `--astro` for a night-sky album. The importer accepts JPEG, PNG, WebP, AVIF or TIFF when supported by Pillow. Export iPhone HEIC files to JPEG first. The importer creates web-sized WebPs and thumbnails, applies orientation, strips photo metadata, and rebuilds only `photography.html`. Your source photos remain where they are.

### Change the cover, order or captions

Each album lives in `albums/<album-slug>/`. Edit that album’s `album.json`:

- `cover` is the exact filename of the cover image in the album.
- `captions` is a map from filenames to text. Write a short description of what the photo shows for accessibility.
- `order` is optional and lists image filenames in your chosen order. Unlisted images are appended alphabetically.
- `category` is `Travel` or `Astrophotography`.
- `cover_position` is an optional pair of percentages. For example, `[50, 35]` centres the cover horizontally and shows more of its upper third.
- `position` is an optional integer for album order. Smaller values appear first. Albums without a position follow in date order.
- Set `listed` to `false` to hide an album card while preserving its direct link.

Then run `python3 tools/build.py --photos-only`. Commit the updated album folder and the generated `photography.html`. The site itself needs no Python or build step on GitHub Pages.

## Credits and media

- The opening Moon film uses the [NASA SVS LROC color mosaic](https://svs.gsfc.nasa.gov/4720/). The 48-second file is one complete revolution at constant speed. Visitors can pause it. Reduced-motion users see a still. The film pauses offscreen.
- The LUNA-AEGIS page uses the original Connecting Ridge terrain-shadow simulation, a horizon diagram and a pilot site layout from the research summary, and the original pixel cross-check of [NASA SVS illumination frames](https://svs.gsfc.nasa.gov/4930/).
- The photography cover is a cropped Moon photograph from the Night Sky album. The five featured albums use the supplied travel and night-sky photographs.
