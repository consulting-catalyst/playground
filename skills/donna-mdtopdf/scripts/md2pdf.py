#!/usr/bin/env python3
"""Markdown -> GitHub-CSS-styled PDF -> zip (headless Chrome).

Reproduces the VS Code "Markdown PDF" (yzane.markdown-pdf) + github-markdown CSS
workflow on the command line:

    markdown  ->  HTML (github-markdown CSS injected)  ->  Chromium print-to-pdf

Korean (and any non-ASCII) filenames are preserved end to end, including inside
the zip (UTF-8 flag set via Python's zipfile).

Usage:
    python3 md2pdf.py --src ./lecture                 # PDFs -> ./lecture-pdf/
    python3 md2pdf.py --src ./lecture --zip            # + ./lecture-pdf.zip
    python3 md2pdf.py --src ./docs --out ./out --zip docs.zip
    python3 md2pdf.py --src . --recursive --zip

Requires: python3, the `markdown` pip package (auto-installed if missing),
and Google Chrome / Chromium / Microsoft Edge for the print-to-pdf step.
"""
from __future__ import annotations

import argparse
import html
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import zipfile

HERE = pathlib.Path(__file__).resolve().parent
DEFAULT_CSS = HERE.parent / "assets" / "github-markdown.css"

# Print/layout tweaks layered on top of the github-markdown CSS.
PRINT_CSS = """
@page { size: A4; margin: 18mm 16mm; }
html, body { background:#ffffff !important; color:#1f2328 !important; }
body { margin: 0; padding: 0; }
pre, table, blockquote, img { break-inside: avoid; }
h1, h2, h3, h4 { break-after: avoid; }
img { max-width: 100%; }
a { color:#0969da; }
"""

MD_EXTENSIONS = [
    "fenced_code", "tables", "sane_lists", "attr_list",
    "def_list", "footnotes", "md_in_html", "toc",
]

CHROME_CANDIDATES = [
    # macOS
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    # Windows
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]
CHROME_ON_PATH = ["google-chrome", "google-chrome-stable", "chromium",
                  "chromium-browser", "chrome", "microsoft-edge", "msedge"]


def find_chrome(override: str | None) -> str:
    if override:
        if pathlib.Path(override).exists() or shutil.which(override):
            return override
        sys.exit(f"--chrome not found: {override}")
    # Windows %LOCALAPPDATA% install
    local = os.environ.get("LOCALAPPDATA")
    if local:
        CHROME_CANDIDATES.append(
            str(pathlib.Path(local) / "Google/Chrome/Application/chrome.exe"))
    for c in CHROME_CANDIDATES:
        if pathlib.Path(c).exists():
            return c
    for name in CHROME_ON_PATH:
        found = shutil.which(name)
        if found:
            return found
    sys.exit(
        "No Chrome/Chromium/Edge found. Install Google Chrome or pass "
        "--chrome /path/to/chrome.")


def ensure_markdown():
    try:
        import markdown  # noqa: F401
        return
    except ImportError:
        pass
    print("  installing `markdown` (pip, zscaler-safe trusted-host) ...")
    subprocess.run(
        [sys.executable, "-m", "pip", "install", "--quiet",
         "--trusted-host", "pypi.org",
         "--trusted-host", "files.pythonhosted.org",
         "markdown"],
        check=True,
    )


# Chrome stderr fragments that mean "a sandbox blocked me", not a real
# rendering error. We surface these with an actionable hint instead of a
# raw traceback, so the caller knows to re-run with the sandbox disabled.
SANDBOX_HINTS = (
    "Operation not permitted",
    "Failed to create socket directory",
    "socket directory",
    "crashpad",
    "cannot create",
)


def render_pdf(chrome: str, html_file: pathlib.Path,
               pdf_file: pathlib.Path) -> None:
    # NOTE: do NOT pass --user-data-dir. With `--headless=new` a real
    # user-data-dir makes Chrome behave like a persistent browser and it
    # never exits after --print-to-pdf (the process hangs). The ephemeral
    # default headless profile exits cleanly and does not collide with a
    # Chrome the user already has open. A timeout is the safety net.
    cmd = [
        chrome, "--headless=new", "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_file}",
        html_file.as_uri(),
    ]
    try:
        subprocess.run(cmd, check=True, timeout=120,
                       stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    except subprocess.TimeoutExpired:
        # Some Chrome builds linger; the PDF is usually already written.
        if not pdf_file.exists():
            raise
    except subprocess.CalledProcessError as e:
        # The PDF sometimes lands despite a non-zero exit code — accept it.
        if pdf_file.exists():
            return
        err = (e.stderr or b"").decode("utf-8", "replace").strip()
        if any(h in err for h in SANDBOX_HINTS):
            sys.exit(
                "Chrome could not create its profile/crashpad/socket "
                "directories — this is a SANDBOX restriction, not a Chrome "
                "bug.\n\n"
                "  -> Re-run this command with the sandbox DISABLED.\n"
                "     In Claude Code: dangerouslyDisableSandbox: true.\n"
                "     (Plain terminals / schedulers are unaffected.)\n\n"
                "Do NOT add --user-data-dir to work around it: with "
                "--headless=new that makes Chrome hang instead of exiting.\n\n"
                f"--- chrome stderr ---\n{err}")
        sys.exit(
            f"Chrome --print-to-pdf failed (exit {e.returncode}) for "
            f"{html_file.name}.\n\n--- chrome stderr ---\n{err}")


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Markdown -> GitHub-styled PDF -> zip")
    ap.add_argument("--src", default=".",
                    help="folder containing .md files (default: cwd)")
    ap.add_argument("--out", default=None,
                    help="output dir for PDFs (default: <src>-pdf)")
    ap.add_argument("--zip", nargs="?", const="__AUTO__", default=None,
                    metavar="NAME",
                    help="also create a zip (optional name; default <out>.zip)")
    ap.add_argument("--css", default=str(DEFAULT_CSS),
                    help="CSS stylesheet (default: bundled github-markdown.css)")
    ap.add_argument("--chrome", default=None,
                    help="path to Chrome/Chromium/Edge binary (default: auto)")
    ap.add_argument("--recursive", action="store_true",
                    help="recurse into subfolders (mirrors tree in output)")
    args = ap.parse_args(argv)

    src = pathlib.Path(args.src).resolve()
    if not src.is_dir():
        sys.exit(f"--src is not a directory: {src}")
    out = pathlib.Path(args.out).resolve() if args.out else \
        src.parent / f"{src.name}-pdf"
    css_path = pathlib.Path(args.css)
    if not css_path.exists():
        sys.exit(f"CSS not found: {css_path}")

    chrome = find_chrome(args.chrome)
    ensure_markdown()
    import markdown

    pattern = "**/*.md" if args.recursive else "*.md"
    files = sorted(src.glob(pattern))
    if not files:
        sys.exit(f"no .md files in {src}")

    css = css_path.read_text(encoding="utf-8")
    md = markdown.Markdown(extensions=MD_EXTENSIONS, output_format="html5")
    out.mkdir(parents=True, exist_ok=True)
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="md2pdf_"))
    made: list[pathlib.Path] = []

    print(f"src   {src}")
    print(f"out   {out}")
    print(f"css   {css_path}")
    print(f"chrome{'':1}{chrome}\n")

    for p in files:
        rel = p.relative_to(src).with_suffix(".pdf")
        pdf_file = out / rel
        pdf_file.parent.mkdir(parents=True, exist_ok=True)
        md.reset()
        body = md.convert(p.read_text(encoding="utf-8"))
        doc = (
            "<!doctype html>\n<html lang=\"ko\"><head><meta charset=\"utf-8\">"
            f"<title>{html.escape(p.stem)}</title>\n<style>\n{css}\n{PRINT_CSS}\n"
            f"</style></head>\n<body>\n{body}\n</body></html>"
        )
        html_file = tmp / (p.stem + ".html")
        html_file.write_text(doc, encoding="utf-8")
        render_pdf(chrome, html_file, pdf_file)
        made.append(pdf_file)
        print(f"  ok  {rel}")

    print(f"\n{len(made)} PDF(s) -> {out}")

    if args.zip is not None:
        zip_name = (f"{out.name}.zip" if args.zip == "__AUTO__"
                    else (args.zip if args.zip.endswith(".zip")
                          else args.zip + ".zip"))
        zip_path = out.parent / zip_name
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
            for pdf_file in made:
                # arcname: <out.name>/<relative pdf path>  (UTF-8 names preserved)
                arc = pathlib.Path(out.name) / pdf_file.relative_to(out)
                zf.write(pdf_file, arcname=str(arc))
        print(f"zip   {zip_path}  ({zip_path.stat().st_size // 1024} KB, "
              f"{len(made)} files)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
