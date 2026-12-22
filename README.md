# PrevitQ

Projet de **prévision** en Python : préparation des données, entraînement de modèles, évaluation et application de démonstration.

## Structure du projet

```
PrevitQ/
├── app/                 # Application (ex. Streamlit)
├── configs/             # Fichiers de configuration
├── data/
│   ├── raw/             # Données brutes (non versionnées)
│   └── processed/       # Données préparées (non versionnées)
├── models/              # Modèles entraînés (non versionnés)
├── notebooks/           # Notebooks d'exploration et d'entraînement
├── reports/
│   └── figures/         # Figures et résultats d'évaluation
├── src/                 # Code source réutilisable
├── requirements.txt
├── .gitignore
└── README.md
```

## Prérequis

- **Python 3.10+** (recommandé)
- `pip` et un environnement virtuel

## Installation

Depuis la racine du projet :

```bash
python -m venv .venv
```

Activation :

```bash
# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

Puis installer les dépendances :

```bash
pip install -r requirements.txt
```

## Données

Les dossiers `data/raw/` et `data/processed/` ne sont **pas** inclus dans le dépôt (fichiers souvent trop volumineux). Placez les jeux de données localement avant d'exécuter les notebooks ou le code source.

## Modèles

Les modèles entraînés sont enregistrés dans `models/` et ignorés par Git. Conservez une copie locale après l'entraînement, ou réentraînez à partir des notebooks.

## Utilisation

1. Placer les données dans `data/raw/`.
2. Explorer et préparer les données dans `notebooks/`.
3. Entraîner et sauvegarder un modèle dans `models/`.
4. Lancer l'application de démonstration une fois `app/` prêt, par exemple :

```bash
streamlit run app/app.py
```

Puis ouvrir l'URL indiquée dans le terminal (souvent `http://localhost:8501`).

## Licence / crédits

Projet pédagogique.
