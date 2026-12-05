"""Configuration file for the Sphinx documentation of the BankAccount Manager."""

__author__ = "Saad Nidae"
__version__ = "1.0.0"

# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
import sys

# Make the project packages importable by autodoc (the project is one folder up).
sys.path.insert(0, os.path.abspath(".."))

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'BankAccount Manager'
copyright = '2026, Saad Nidae'
author = 'Saad Nidae'
release = '1.0.0'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "sphinx.ext.autodoc",   # builds the documentation from the docstrings
    "sphinx.ext.napoleon",  # understands the Args/Returns/Raises docstring sections
]

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

language = 'en'

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "sphinx_rtd_theme"
html_static_path = ['_static']

# -- Autodoc options ---------------------------------------------------------

# Applied to every autoclass directive. Private members are excluded by default.
autodoc_default_options = {
    "members": True,                            # public members
    "undoc-members": True,                      # members without a docstring
    "special-members": "__init__, __str__",     # magic methods
    "show-inheritance": True,                   # base classes
    "exclude-members": "staticMetaObject",      # attribute added by PySide6 to every Qt class
}

# List the members in the order they are written in the source code.
autodoc_member_order = "bysource"
