# academy-site-generator

Generates a self-contained, multi-page static academy website — no external
dependencies, no required JavaScript, all links relative — so it drops onto any
static host and works from any base path.

## Usage

    python3 gen_academy.py --out site

Each run produces a different academy (name, departments, courses, faculty,
accent color, and body text) unless you pass `--seed`. Run it again before each
deployment so every hosted copy is unique rather than a shared fingerprint.

Options:

    --out DIR     output directory (default: site)
    --name NAME   fixed academy name (default: random)
    --seed N      fixed seed for reproducible output (default: random each run)

Output is ~70 internally-linked HTML pages plus `style.css`, `robots.txt` and
`sitemap.xml`. Copy the output directory to any static host.
