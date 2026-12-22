# PrevitQ

Projet de **prévision** en Python : préparation des données, entraînement de modèles, évaluation et application de démonstration.

## Structure du projet

```
PrevitQ/
├── .github/workflows/   # Pipeline CI (GitHub Actions)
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
├── tests/               # Tests automatisés
├── requirements.txt
├── requirements-dev.txt
├── requirements-lock.txt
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

Pour développer et lancer les tests :

```bash
pip install -r requirements-dev.txt
pytest -q
ruff check src tests
```

Le pipeline CI installe les versions verrouillées de `requirements-lock.txt`. Pour régénérer ce fichier sous Linux avec Python 3.12 :

```bash
pip install pip-tools
pip-compile --generate-hashes --allow-unsafe --output-file requirements-lock.txt requirements-dev.txt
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

## Branches

Deux branches long terme :

- `main` garde une version stable, celle qu'on peut montrer.
- `develop` reçoit le travail en cours.

Chaque tâche part de `develop` sur une branche `feature/...`, puis y revient par pull request. `main` est mise à jour depuis `develop`, aussi par pull request.

## Intégration continue

Le workflow [`.github/workflows/ci.yml`](.github/workflows/ci.yml) installe Python 3.12, les dépendances, puis lance `ruff` et `pytest`. Il tourne sur chaque push vers `main` ou `develop`, sur chaque pull request vers l'une de ces branches, et à la demande depuis l'onglet Actions.

## Licence / crédits

Projet pédagogique.
