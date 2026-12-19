# Explainer Kit sales page

A static site with no server and no build tools. Upload the whole `site/` folder to any static host:
- **Netlify:** drag and drop the folder at app.netlify.com/drop.
- **GitHub Pages:** push the folder and turn on Pages.
- **osintjourno.com:** put it under `/kit/`.

**To change something** (prices, text, email), edit `src.html`, then run `python build.py`, which rewrites `index.html`.
- Prices are in the "PRICING" section.
- The email address appears in `MAIL = ...` in the script, in the footer and in the form.

**How buying works:**
1. The form writes a ready-made email to team@osintjourno.com.
2. You reply with a payment link (Razorpay or UPI).
3. After payment, you send the download link.

**Media:**
- `media/pro_demo.mp4`: the Pro demo, rendered by the kit.
- `img/`: one still per visual.
- `media/earth_*.jpg`: NASA textures (public domain) for the live globe.
- `media/india.json`: the India outline (Natural Earth, India's official boundaries).

Fonts are SIL OFL; their licences are in `fonts/`. The globe uses three.js, loaded from unpkg.
