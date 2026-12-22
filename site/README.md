# SEED IT Technologies website

Static site, no build step. Upload everything in this folder to the web root of `www.seedittechnologies.com`.

- `index.html`: page, styles and script. Programme, pathway and FAQ copy is plain HTML.
- `assets/`: logo, Anek Latin font by Ek Type (SIL OFL 1.1), Lenis 1.1.18 (MIT) and photos.
  - `student-*.webp`: licensed Adobe Stock photos with the background removed. They are models, not SEED students, so do not caption them as such. Stock numbers: laptop 609826336, notebooks 420067884, coding 1908958352, workshop 417639656, pointing 624044568, smiling 219901847, writing 427177946, interview 373258499 (mirrored), confident 279614079.
  - `founder-*.webp`: brochure portraits with the background removed and colour softened. Faces are not altered. Replace with original camera photos when available.
  - All photos are transparent. They all sit on the evening sky gradient, `--dusk` in `index.html`. The morning scene uses `--dawn`.
- Opening scroll scene: `draw()` in `index.html` moves the windows from evening to night to morning. Visitors who prefer reduced motion, or have no JavaScript, get a still version.
- `robots.txt`, `sitemap.xml`: assume the domain above. Change them, the canonical tag and the Open Graph URLs if it differs.
- `python3 bundle.py out.html`: writes a single self-contained HTML file.

The enquiry form has no server. It opens WhatsApp (+91 96777 71912) or an email to training@seedittechnologies.com with the message filled in.
