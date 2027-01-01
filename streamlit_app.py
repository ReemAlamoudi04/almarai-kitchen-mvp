"""Interactive, synthetic Almarai Kitchen student demo for Streamlit Community Cloud."""
from pathlib import Path
import base64
import mimetypes
import re

import streamlit as st

ROOT = Path(__file__).resolve().parent / "dist"


def embed_asset(relative_name: str) -> str:
    """Return a data URL for a trusted asset bundled with this repository."""
    path = (ROOT / relative_name).resolve()
    if not path.is_relative_to(ROOT) or not path.is_file():
        raise ValueError(f"Invalid bundled asset: {relative_name}")
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    if path.suffix == ".woff2":
        mime = "font/woff2"
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


def bundle_version() -> tuple:
    """Change whenever a file in dist/ changes, so pushed updates are not hidden by the cache."""
    return tuple((str(p.relative_to(ROOT)), p.stat().st_mtime_ns, p.stat().st_size) for p in sorted(ROOT.rglob("*")) if p.is_file())


@st.cache_data(show_spinner=False, max_entries=1)
def bundled_page(version: tuple) -> str:
    """Inline the checked-in source and assets so the demo works without a second host."""
    page = (ROOT / "index.html").read_text(encoding="utf-8")
    for name in ("fonts.css", "style.css", "brand.css"):
        css = (ROOT / name).read_text(encoding="utf-8")
        css = re.sub(r"url\(['\"]?(assets/[^)'\"]+)['\"]?\)", lambda m: f"url('{embed_asset(m.group(1))}')", css)
        page = page.replace(f'<link rel="stylesheet" href="{name}">', f"<style>{css}</style>")
    for name in ("i18n.js", "app.js"):
        js = (ROOT / name).read_text(encoding="utf-8")
        js = re.sub(r'(?<=src=")(assets/[^"\s]+)', lambda m: embed_asset(m.group(1)), js)
        js = js.replace("</script", "<\\/script")
        page = page.replace(f'<script src="{name}"></script>', f"<script>{js}</script>")
    return page


st.set_page_config(page_title="Almarai Kitchen | Student concept demo", layout="wide", initial_sidebar_state="collapsed")
st.markdown("<style>[data-testid='stMainBlockContainer']{padding:0!important;max-width:100%!important;} [data-testid='stHeader']{display:none!important;} [data-testid='stVerticalBlock']{gap:0!important;} [data-testid='stElementContainer']:has(iframe){height:100dvh!important;flex:0 0 100dvh!important;} [data-testid='stToolbar']{display:none!important;} iframe{border:0!important;width:100%!important;height:100dvh!important;display:block;} </style>", unsafe_allow_html=True)
# The app remains a self-contained front end with per-browser demo state.
# No recipes, payment information, or personal data are sent to a server.
st.iframe(bundled_page(bundle_version()), height=1000)
