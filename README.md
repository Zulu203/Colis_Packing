# Colis Packing MVP (Streamlit)

MVP pour optimiser le rangement de colis (3D bin packing) dans un conteneur.

## Installation (venv recommandé)

```bash
python -m venv .venv
# Windows PowerShell
. .venv/Scripts/Activate.ps1
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```

## Lancer l'app

```bash
streamlit run app.py
```

## Structure

```
colis_packing_mvp/
├─ app.py
├─ requirements.txt
├─ pyproject.toml
└─ src/
   └─ packing/
      ├─ __init__.py
      ├─ models.py
      ├─ heuristics.py
      ├─ optimizer.py
      └─ visualize.py
```
