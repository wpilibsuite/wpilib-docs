# Configuration file for the Sphinx documentation builder.
#
# Settings shared with the WPILib docs are in shared/sphinx_base_conf.py. This
# file only sets what is specific to the FRC docs.

# -- Path setup --------------------------------------------------------------

from pathlib import Path
import sys

_SOURCE_DIR = Path(__file__).resolve().parent

# The repo root, for the shared configuration
sys.path.insert(0, str(_SOURCE_DIR.parents[1]))

from shared.sphinx_base_conf import *

# -- Project information -----------------------------------------------------

project = "FRC Documentation"

# -- General configuration ---------------------------------------------------

# Configure OpenGraph support
ogp_site_url = "https://frcdocs.wpilib.org/en/latest/"
ogp_site_name = "FRC Documentation"
ogp_custom_meta_tags = ogp_meta_tags("#003974")

# Set location of pages to be indexed by delta
delta_doc_path = "frc-docs/source"

# Link to the WPILib docs with :external+wpilib:doc:, :external+wpilib:ref: and
# :external+wpilib:term:. Links point at the stable WPILib docs, but resolve
# against the latest inventory, which is built from the same branch as these docs.
# A local WPILib docs build is used first if there is one, so that a page can be
# renamed in the same PR as the links to it. If that build is out of date, rebuild
# or delete it.
intersphinx_mapping = {
    **intersphinx_mapping,
    "wpilib": (
        "https://docs.wpilib.org/en/stable/",
        (
            "../../wpilib-docs/build/html/objects.inv",
            "https://docs.wpilib.org/en/latest/objects.inv",
        ),
    ),
}

# List of patterns, relative to source directory, that match files and
# directories to ignore when looking for source files.
# This pattern also affects html_static_path and html_extra_path.
exclude_patterns = [
    "docs/yearly-overview/2020-Game-Data.rst",
]

# Specify files to ignore during SizeCheck
IMAGE_SIZE_EXCLUSIONS = [
    "docs/controls-overviews/images/frc-control-system-layout-ctre.svg",
    "docs/controls-overviews/images/frc-control-system-layout-rev.svg",
    "docs/controls-overviews/images/frc-control-system-layout-basic.svg",
]

# -- Options for HTML output -------------------------------------------------

# Sidebar logo
html_logo = "assets/first-robotics-competition-logo.png"

# Specify canonical root
# This tells search engines that this domain is preferred
html_baseurl = "https://frcdocs.wpilib.org/en/latest/"

html_theme_options = {
    "announcement": (
        "You’re on the new FRC Docs site. Please report any issues you encounter "
        "during the transition on "
        '<a href="https://github.com/wpilibsuite/wpilib-docs/issues">GitHub</a>.'
    ),
    "light_css_variables": {
        "color-sidebar-background": "#003974",
        "color-sidebar-brand-text": "#ffffffcc",
        "color-sidebar-link-text--top-level": "#d9d9d9",
        "color-background-hover": "#023160",
        "color-sidebar-link-text": "#acb1b9",
        "color-sidebar-caption-text": "#81868d",
    },
}

html_context = {
    **html_context,
    "conf_py_path": "/frc-docs/source/",  # Path in the checkout to the docs root
}

# -- Options for latex generation --------------------------------------------

latex_documents = [(master_doc, "frc-docs.tex", project, author, "manual")]
