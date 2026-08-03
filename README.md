# Monolith Static Site Generator

Monolith is a small static site generator written in Python. It takes markdown files from `content/`, converts them into HTML, copies shared assets from `static/`, and writes the generated site into `docs/` for GitHub Pages.

The project supports two build modes:

- Local development, where links assume the site is hosted at `/`
- Production builds, where links are rewritten to a custom base path such as `/REPO_NAME/`

## What It Does

- Recursively walks every markdown file in `content/`
- Converts each markdown page to HTML using `template.html`
- Copies static assets from `static/` into the generated site
- Writes the final site to `docs/`
- Rewrites internal links and asset URLs so the site works both locally and on GitHub Pages

## Project Layout

- `src/main.py` contains the build logic and entry point
- `src/markdown_to_html_node.py` converts markdown blocks into HTML nodes
- `template.html` is the page shell used for every generated page
- `content/` contains the source markdown pages
- `static/` contains shared CSS, images, and other assets
- `docs/` is the generated output directory for deployment
- `main.sh` runs the local build and starts a web server
- `build.sh` creates a production build with the GitHub Pages base path

## Requirements

- Python 3
- No third-party packages are required

## Local Usage

To generate the site locally and serve it on port 8888, run:

```bash
bash main.sh
```

This will:

1. Rebuild the site into `docs/`
2. Start a simple HTTP server on `http://localhost:8888`

For local testing, `src/main.py` defaults to the base path `/`.

## Production Build

To build the site for GitHub Pages, run:

```bash
bash build.sh
```

`build.sh` calls `src/main.py` with the repository base path, for example `/monolith/`.

If your GitHub repository name is different, update the base path in `build.sh` to match your repo name.

## GitHub Pages Deployment

This project is designed to publish from the `docs/` directory on the `main` branch.

After building:

1. Push your changes to GitHub
2. Open your repository settings on GitHub
3. Go to Pages under Code and automation
4. Set the source to `main` and the `docs/` directory
5. Save the settings

Once configured, GitHub Pages will serve the generated site from your repository URL.

## Customization

### Add or edit content

Create or update markdown files inside `content/`.

The folder structure in `content/` becomes the folder structure in `docs/`.

Examples:

- `content/index.md` becomes `docs/index.html`
- `content/blog/tom/index.md` becomes `docs/blog/tom/index.html`

### Change the page template

Edit `template.html` to change the HTML wrapper used for every page.

The template currently expects these placeholders:

- `{{ Title }}` for the page title
- `{{ Content }}` for the rendered HTML body

### Change styling

Edit `static/index.css` to change the site’s look and feel.

Add more assets such as images, fonts, or additional CSS files under `static/` and they will be copied into the generated site.

### Change the base path

`src/main.py` accepts a base path as the first CLI argument.

- Local build: `python3 src/main.py` uses `/`
- Production build: `python3 src/main.py "/REPO_NAME/"`

This is what makes the same code work both on localhost and on GitHub Pages.

## Notes

- `docs/` is generated output and should be rebuilt whenever content or templates change
- Keep markdown page titles as a single top-level `#` heading so page titles can be extracted correctly
- Internal links should start with `/` in markdown; the build process rewrites them for the configured base path
