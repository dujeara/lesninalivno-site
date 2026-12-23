# Lesnina Livno – Namještaj i opremanje doma

Statička web-stranica (jedna stranica `index.html`, bez build koraka).

## Struktura
- `index.html` – cijela stranica sa svim podstranicama
- `assets/` – fontovi i JavaScript biblioteke (React, htm)
- `img/` – slike proizvoda i paketi slika
- `data/` – paketi slika (elementi, materijali, Namještaj po mjeri)
- `netlify.toml` – postavke za Netlify
- `.nojekyll` – potrebno za GitHub Pages

## Objava
**Netlify:** Add new site → Import an existing project → GitHub → izaberite ovaj repozitorij.
Build command ostavite prazno, Publish directory: `.`

**GitHub Pages:** Settings → Pages → Source: *Deploy from a branch* → `main` / `(root)`.
