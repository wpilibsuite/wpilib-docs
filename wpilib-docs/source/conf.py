# Configuration file for the Sphinx documentation builder.
#
# Settings shared with the FRC docs are in shared/sphinx_base_conf.py. This file
# only sets what is specific to the WPILib docs.

# -- Path setup --------------------------------------------------------------

from pathlib import Path
import sys

_SOURCE_DIR = Path(__file__).resolve().parent

# The repo root, for the shared configuration, and this directory, for the
# WPILib-only extensions in _extensions
sys.path.insert(0, str(_SOURCE_DIR.parents[1]))
sys.path.insert(0, str(_SOURCE_DIR))

from shared.sphinx_base_conf import *

# -- Project information -----------------------------------------------------

project = "WPILib Documentation"

# -- General configuration ---------------------------------------------------

extensions = extensions + ["_extensions.controls_js_sim"]

# Configure OpenGraph support
ogp_site_url = "https://docs.wpilib.org/en/stable/"
ogp_site_name = "WPILib Documentation"
ogp_custom_meta_tags = ogp_meta_tags("#AC2B37")

# Set location of pages to be indexed by delta
delta_doc_path = "wpilib-docs/source"

# Link to the FRC docs with :external+frc:doc:, :external+frc:ref: and
# :external+frc:term:. Links point at the stable FRC docs, but resolve against
# the latest inventory, which is built from the same branch as these docs.
intersphinx_mapping = {
    **intersphinx_mapping,
    "frc": (
        "https://frcdocs.wpilib.org/en/stable/",
        "https://frcdocs.wpilib.org/en/latest/objects.inv",
    ),
}

# List of patterns, relative to source directory, that match files and
# directories to ignore when looking for source files.
# This pattern also affects html_static_path and html_extra_path.
exclude_patterns = [
    "docs/beta/*",
]

# Specify files to ignore during SizeCheck
IMAGE_SIZE_EXCLUSIONS = [
    "docs/networking/networking-introduction/diagrams/mixing-static-dynamic.drawio.svg",
    "docs/software/vision-processing/introduction/diagrams/vision-code-on-a-coprocessor.drawio.svg",
]

# -- Options for HTML output -------------------------------------------------

# Sidebar logo
html_logo = "assets/wpilibDocsLogo.png"

# Specify canonical root
# This tells search engines that this domain is preferred
html_baseurl = "https://docs.wpilib.org/en/stable/"

html_theme_options = {
    "announcement": (
        "FRC Docs is moving to its own site. Please report any issues you encounter during the transition on "
        '<a href="https://github.com/wpilibsuite/wpilib-docs/issues">GitHub</a>.'
    ),
    "light_css_variables": {
        "color-sidebar-background": "#AC2B37",
        "color-sidebar-brand-text": "#ffffffcc",
        "color-sidebar-link-text--top-level": "#d9d9d9",
        "color-background-hover": "#922430",
        "color-sidebar-link-text": "#d9d9d9",
        "color-sidebar-caption-text": "#c5cbd1",
    },
}

html_context = {
    **html_context,
    "conf_py_path": "/wpilib-docs/source/",  # Path in the checkout to the docs root
}
