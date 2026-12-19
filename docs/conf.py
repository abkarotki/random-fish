"""Sphinx configuration; ``make doc`` builds it."""

from importlib.metadata import version as _dist_version

project = "Random Fish"
author = "Aliaksandr Karotki"
copyright = f"2025, {author}"
release = _dist_version("random-fish")
version = ".".join(release.split(".")[:2])

extensions: list[str] = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
]
templates_path: list[str] = []
exclude_patterns: list[str] = ["build", "Thumbs.db", ".DS_Store"]
autodoc_member_order = "bysource"

html_theme = "alabaster"
