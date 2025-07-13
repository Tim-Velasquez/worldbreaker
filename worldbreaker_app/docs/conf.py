"""Sphinx configuration."""
project = "World Breaker"
author = "Tim Velasquez"
copyright = "2025, Tim Velasquez"
extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx_click",
    "myst_parser",
]
autodoc_typehints = "description"
html_theme = "furo"
