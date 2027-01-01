# Almarai Kitchen | Foodservice intelligence

Independent MBSC student concept — **not an official Almarai product**. This is an interactive Arabic/English proof of concept using synthetic catalog, demand, branch, quality and financing data. No actual orders, bank details, payment processing, credit decisions, or product delivery occur.

## Streamlit Community Cloud

1. Push this demo source to a GitHub repository (this one is public). Do not include research documents, credentials, personal data, or private hosting metadata.
2. At [share.streamlit.io](https://share.streamlit.io/), create an app from the repository's `main` branch, with `streamlit_app.py` as the entry point.
3. In Sharing settings, select public if the app is not already public. Community Cloud allows only one app from a private repository at a time; a public repository avoids that limit.

Run locally:

```sh
python -m pip install -r requirements.txt
streamlit run streamlit_app.py
```

The same `dist/` files can be served as a static site. The Streamlit entry point inlines the checked-in CSS, JavaScript, and font/image assets into its own iframe, so a second live website is not required. Browser-local demo state has no server-side database. The role switch is for demonstration, not authentication. The restaurant account can order several brands and branches together; deferred orders remain uncommitted until a simulated referral and approval. All payment methods are illustrative.

Demo images and Almarai marks are used for the educational concept only. The scenes, truck, milk and juice art, icons and logo in `dist/assets/brand/` come from the MBSC x Almarai student briefing deck and are not covered by an open licence; the colours and icon rules that use them are in `dist/brand.css`. Almarai font is distributed under its bundled SIL Open Font License (`dist/assets/fonts/OFL.txt`).

## Updating, redeploying and rolling back

Community Cloud is linked to this repository's `main` branch.

- **Deployment settings:** repository `ReemAlamoudi04/almarai-kitchen-mvp`, branch `main`, main file `streamlit_app.py`, Python 3.13. Changing the Python version later means deleting and redeploying the app.
- **Update:** edit, run locally, then `git push origin main`. The app picks up the change automatically. Refresh the page to see it. If something looks stuck, choose **Reboot app** in the app's menu on share.streamlit.io.
- **Roll back:** `git revert <commit>` followed by `git push origin main`. This keeps history intact; do not force-push.
- **Upgrade Streamlit:** the version is pinned in `requirements.txt` because `streamlit_app.py` styles Streamlit's own page elements. After raising it, check locally that the language switch and cart in the top bar are still clickable.
