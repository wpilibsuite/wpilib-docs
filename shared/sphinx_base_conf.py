# Sphinx configuration shared by the WPILib and FRC docs.
#
# Each site's conf.py imports everything from here, then sets its own values:
# project, URLs, theme colors, announcement, exclusions and paths.
# For a full list of options see the documentation:
# http://www.sphinx-doc.org/en/master/config

# -- Path setup --------------------------------------------------------------

from pathlib import Path
import sys
import os

SHARED_DIR = Path(__file__).resolve().parent

# Extensions used by both sites
sys.path.insert(0, str(SHARED_DIR / "extensions"))

# -- Project information -----------------------------------------------------

copyright = "2026, FIRST and other WPILib Contributors. This work is licensed under a Creative Commons Attribution 4.0 International License"
author = "WPILib"
version = "2027"


# -- General configuration ---------------------------------------------------

# Add any Sphinx extension module names here, as strings. They can be
# extensions coming with Sphinx (named 'sphinx.ext.*') or your custom
# ones.
extensions = [
    "sphinx_design",
    "sphinx.ext.mathjax",
    "sphinx.ext.todo",
    "sphinx.ext.autosectionlabel",
    "sphinx.ext.intersphinx",
    "sphinxcontrib.rsvgconverter",
    "sphinxcontrib.video",
    "sphinxcontrib.youtube",
    "sphinxext.delta",
    "sphinxext.opengraph",
    "sphinxext.rediraffe",
    "sphinxext.remoteliteralinclude",
    "sphinxext.toptranslators",
    "sphinxext.mimictoc",
    "hoverxref.extension",
    "notfound.extension",
    "versionwarning.extension",
    "sphinx.ext.viewcode",
    "sphinx-prompt",
    "sphinx_toolbox.collapse",
    "sphinx_copybutton",
    "sphinx_contributors",
    "sphinx_last_updated_by_git",
]

local_extensions = [
    "external_redirects",
    "localization",
    "wpilib_release",
    "default_latex_image_settings",
    "redown",
]

if os.getenv("READTHEDOCS") == "True":
    extensions.append("sphinx_build_compatibility.extension")

if os.getenv("PHOTOFINISH_DISABLED") != "True":
    extensions.append("sphinxext.photofinish")

extensions += local_extensions

versionwarning_messages = {
    # "latest": """
    #    The documentation you are currently viewing is for upcoming changes to WPILib.
    #    Please see the <a href="https://docs.wpilib.org" id="versionwarning_href">stable</a> version for the current release of WPILib.
    #    <script>
    #        document.getElementById("versionwarning_href").setAttribute("href", location.href.replace("/latest/", "/stable/"))
    #    </script>
    #    """,
    "latest": """
        The documentation you are currently viewing is for Systemcore.
        Please see the <a href="https://docs.wpilib.org" id="versionwarning_href">2026</a> version for the roboRIO documentation and 2026 WPILib.
        <script>
            document.getElementById("versionwarning_href").setAttribute("href", location.href.replace("/latest/", "/2026/"))
        </script>
        """,
    "stable": """
        The documentation you are currently viewing is for Systemcore.
        Please see the <a href="https://docs.wpilib.org" id="versionwarning_href">2026</a> version for the roboRIO documentation and 2026 WPILib.
        <script>
            document.getElementById("versionwarning_href").setAttribute("href", location.href.replace("/stable/", "/2026/"))
        </script>
        """,
}


versionwarning_admonition_type = "warning"
versionwarning_banner_title = "Warning!"
versionwarning_body_selector = 'article[role="main"]'

# List of languages that wpilib-docs supports
localization_languages = [
    "en",
    "es",
    "fr",
    "he",
    "pt",
    "tr",
    "zh_CN",
]

# Redirect branch
rediraffe_branch = "origin/main"

# File containing redirects
rediraffe_redirects = "redirects.txt"

# Required accuracy for redirect writer
rediraffe_auto_redirect_perc = 80

# Configure OpenGraph support
ogp_image = "https://raw.githubusercontent.com/wpilibsuite/branding/main/export/png/wpilib-icon-256.png"

# Configure photofinish ci mode
photofinish_ci_only = True


def ogp_meta_tags(theme_color):
    """Enables ChiefDelphi support, with the site's theme color."""
    return [
        '<meta property="og:ignore_canonical" content="true" />',
        f'<meta name="theme-color" content="{theme_color}" />',
        '<meta name="google-site-verification" content="xcmdxM0KzMYiAOeJzyF_l2Tn3AHGzPICs9_vX6q2nwM" />',
    ]


# Enable hover content on glossary term
hoverxref_roles = ["term"]
hoverxref_role_types = {"term": "tooltip"}

# TODO Directives omit a warning
todo_emit_warnings = False

# TODO Directives are shown in output
todo_include_todos = False

# Disable following anchors in URLS for linkcheck
linkcheck_anchors = True

# Linkcheck Exclusions
linkcheck_ignore = [
    #    r".*kauailabs.com.*",
    r".*wpilibpi.local.*",
    r".*andymark.com.*",
    #    r".*ti.com/lit/an/spma033a/spma033a.pdf.*",
    r".*java.com.*",
    r".*playingwithfusion.com/contactus.php.*",
    #    r".*vexrobotics.com/docs/.*",
    r".*forums.firstinspires.org.*",
    r".*digikey.com.*",
    r".*chiefdelphi.com.*",
    r".*raspberrypi.com.*",
    r".*stackoverflow.com.*",
    r".*allaboutcircuits.com.*",
    r".*knowledge.ni.com.*",
    r".*reduxrobotics.com.*",
    r".*digilent.com.*",
    r".*digilentinc.com.*",
    r".*electrodragon.com.*",
    r".*filezilla-project.org.*",
    r".*miktex.org.*",
    r".*analog.com.*",
    r".*opencv.org.*",
    r".*strawberryperl.com.*",
    r".*docutils.sourceforge.io.*",
    r".*cppreference.com.*",
    r".*thriftybot.com.*",
    r".*wcproducts.com.*",
    r".*store.ctr-electronics.com.*",
    r".*calib.io.*",
    r".*limelightvision.io.*",
    r".*wiki.debian.org.*",
    r".*bugs.launchpad.net.*",
    r".*community.chocolatey.org.*",
    r".*reca.lc.*",
    r".*statbotics.io.*",
    r".*reddit.com.*",
    r".*littelfuse.com.*",
]

linkcheck_anchors_ignore_for_url = [
    r".*github.com.*",
    r".*ni.com/en/support/downloads/drivers/download.frc-game-tools.html.*",
    r".*developer.apple.com/documentation/technotes/tn3179-understanding-local-network-privacy.*",
]

# Sets linkcheck timeout in seconds
linkcheck_timeout = 30
linkcheck_retries = 3
linkcheck_workers = 1
linkcheck_report_timeouts_as_broken = False

# Specify a standard user agent, as Sphinx default is blocked on some sites
user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36"

# Autosection labels prefix document path and filename
autosectionlabel_prefix_document = True

# Add any paths that contain templates here, relative to the site's source
# directory. Earlier paths win, so a site's own templates override shared ones.
templates_path = ["_templates", str(SHARED_DIR / "_templates")]

# Specify the master doc file, AKA our homepage
master_doc = "index"

# Required to display LaTeX in hover content
hoverxref_mathjax = True

# Use MathJax3 for better page loading times
mathjax_path = "https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"

nitpicky = True

# -- Options for HTML output -------------------------------------------------

# The theme to use for HTML and HTML Help pages.  See the documentation for
# a list of builtin themes.
#
html_theme = "furo"

# Add any paths that contain custom static files (such as style sheets) here,
# relative to the site's source directory. They are copied after the builtin
# static files, so a file named "default.css" will overwrite the builtin
# "default.css". Later paths win, so a site's own files override shared ones.
html_static_path = [str(SHARED_DIR / "_static"), "_static"]

# URL favicon
html_favicon = "assets/FIRSTicon_RGB_withTM.ico"

html_sidebars = {
    "**": [
        "sidebar/scroll-start.html",
        "sidebar/brand.html",
        "sidebar/search.html",
        "sidebar/navigation.html",
        "sidebar/ethical-ads.html",
        "sidebar/scroll-end.html",
        "sidebar/variant-selector.html",
    ]
}

user_options = [
    ("warning-is-error", True),
]


def setup(app):
    app.add_css_file("css/wpilib-rtd.css")

    # Local Api Docs support
    app.add_js_file("js/api-docs-redirect.js")

    # Right-to-left support
    is_rtl = app.config.language in rtl_locale
    app.config.hoverxref_tooltip_side = "left" if is_rtl else "right"
    if is_rtl:
        app.add_css_file("css/wpilib-rtl.css")

    # Fix rtd version/language menu on iOS
    app.add_js_file("js/fix-rtd-menu-ios.js")

    # Launch external links in a new tab/window
    app.add_js_file("js/external-links-new-tab.js")

    # Add 2014 archive link to rtd versions menu
    app.add_js_file("js/version-2014.js")

    if on_pr():
        app.tags.add("prbuild")


# Each site adds "conf_py_path", the path in the checkout to its docs root
html_context = {
    "display_github": True,  # Integrate GitHub
    "github_user": "wpilibsuite",  # Username
    "github_repo": "wpilib-docs",  # Repo name
    "github_version": "main",  # Version
}

# -- Options for latex generation --------------------------------------------

latex_engine = "xelatex"

# Disable xindy support
# See: https://github.com/readthedocs/readthedocs.org/issues/5476
latex_use_xindy = False

latex_elements = {
    "fontpkg": r"""
    \setmainfont{DejaVu Serif}
    \setsansfont{DejaVu Sans}
    \setmonofont{DejaVu Sans Mono}""",
    "preamble": r"""
    \usepackage[titles]{tocloft}
    \cftsetpnumwidth {1.25cm}\cftsetrmarg{1.5cm}
    \setlength{\cftchapnumwidth}{0.75cm}
    \setlength{\cftsecindent}{\cftchapnumwidth}
    \setlength{\cftsecnumwidth}{1.25cm}
    """,
    "fncychap": r"\usepackage[Bjornstrup]{fncychap}",
    "printindex": r"\footnotesize\raggedright\printindex",
}

suppress_warnings = ["epub.unknown_project_files"]
# Remove this when upgrading sphinx-design to 1.0; legacy separators are off by default then.
sd_card_legacy_separators = False


# Options for translation support -------------------------------------------

gettext_compact = False
locale_dirs = ["locale/"]
rtl_locale = ["he"]

github_username = ""
github_repository = ""


# Add Github Token to all Github API Requests made by any extension anywhere

import http.client

original_send = http.client.HTTPConnection.send


def new_send(self, data):
    try:
        headers = dict(
            (a.lower(), b)
            for a, b in (
                header.split(b":", 1) for header in data.strip().split(b"\r\n")[1:]
            )
        )

        new_data = data
        if headers[b"host"].endswith(b"api.github.com"):
            if b"authorization" not in headers:
                if github_token := os.environ.get("GITHUB_TOKEN", None):
                    new_data = (
                        new_data[:-2]  # Remove the last CRLF
                        + b"Authorization: Bearer "
                        + github_token.encode("ascii")
                        + b"\r\n\r\n"
                    )

        original_send(self, new_data)
    except Exception as e:
        original_send(self, data)
        print(
            f"Intercepting a http(s) request failed. Running original request for header: {data}"
        )
        print(f"The exception is: {e}")


http.client.HTTPConnection.send = new_send

intersphinx_mapping = {
    "robotpy": (
        "https://robotpy.readthedocs.io/projects/robotpy/en/2027.1.0b1/",
        None,
    ),
}

# We recommend adding the following config value.
# Sphinx defaults to automatically resolve *unresolved* labels using all your Intersphinx mappings.
# This behavior has unintended side-effects, namely that documentations local references can
# suddenly resolve to an external location.
# See also:
# https://www.sphinx-doc.org/en/master/usage/extensions/intersphinx.html#confval-intersphinx_disabled_reftypes
intersphinx_disabled_reftypes = ["*"]


def on_pr() -> bool:
    return (
        os.getenv("READTHEDOCS_VERSION_TYPE") == "external"
        or os.getenv("GITHUB_EVENT_NAME") == "pull_request"
    )
