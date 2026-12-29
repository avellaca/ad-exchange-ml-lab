"""Smoke tests: the environment is installed and the project packages import."""

import importlib

import pytest


@pytest.mark.parametrize(
    "module",
    ["duckdb", "matplotlib", "numpy", "pandas", "pyarrow", "sklearn"],
)
def test_dependency_imports(module):
    importlib.import_module(module)


@pytest.mark.parametrize(
    "package", ["simulator", "features", "training", "evaluation"]
)
def test_project_package_imports(package):
    importlib.import_module(package)


def test_lightgbm_imports():
    """LightGBM is optional for early experiments, so a load failure only skips."""
    try:
        importlib.import_module("lightgbm")
    except OSError as error:  # macOS without the OpenMP runtime (libomp)
        pytest.skip(f"LightGBM native library failed to load: {error}")
