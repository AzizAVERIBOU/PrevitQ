from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_project_structure():
    expected = [
        "app",
        "configs",
        "data",
        "models",
        "notebooks",
        "reports",
        "src",
        "requirements.txt",
        "requirements-dev.txt",
        "requirements-lock.txt",
    ]
    for name in expected:
        assert (ROOT / name).exists(), f"Élément manquant : {name}"


def test_core_imports():
    import joblib
    import matplotlib
    import numpy
    import pandas
    import sklearn
    import streamlit
    import yaml

    assert pandas.__version__
    assert numpy.__version__
    assert sklearn.__version__
    assert matplotlib.__version__
    assert streamlit.__version__
    assert joblib.__version__
    assert yaml.__version__
