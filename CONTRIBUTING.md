# Cum contribui la proiect-final

Mulțumim că vrei să ajuți. Regulile de mai jos țin istoricul proiectului curat.

## Raportarea problemelor

1. Verifică în tab-ul **Issues** dacă problema nu a fost deja raportată.
2. Deschide un Issue nou cu un titlu scurt, pașii de reproducere, rezultatul așteptat și cel obținut.
3. Pune eticheta potrivită: `bug` pentru erori, `enhancement` pentru idei noi.

## Propunerea modificărilor

1. Creează o ramură din `main` cu un nume care spune ce faci, de exemplu `feature-export` sau `fix-media`.
2. Fă commituri mici, cu mesaje clare la timpul trecut („Adaugat…”, „Corectat…”).
3. Rulează testele local înainte de push:

   ```bash
   pip install -r requirements.txt
   pytest
   ```

4. Deschide un Pull Request către `main`. În descriere scrie ce s-a schimbat și cum se verifică; pentru modificări de interfață atașează capturi „before/after”.
5. PR-ul se îmbină după ce testele automate (GitHub Actions) trec și după cel puțin un review.

## Stilul codului

- Python 3.10 sau mai nou, cod formatat după PEP 8.
- Fiecare funcție nouă din `note.py` are cel puțin un test în `tests/`.

## Licență

Contribuțiile sunt publicate sub licența MIT a proiectului (vezi `LICENSE`).
