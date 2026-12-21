"""Generate cross-site redirects alongside Rediraffe's local redirects."""

from html import escape
from pathlib import Path

from sphinx.errors import ExtensionError
from sphinxext.rediraffe import create_graph, create_simple_redirects

HTML_BUILDERS = {"html", "dirhtml", "readthedocs", "readthedocsdirhtml"}


def write_external_redirects(app, exception):
    if exception is not None or app.builder.name not in HTML_BUILDERS:
        return

    redirects_path = Path(app.srcdir) / app.config.rediraffe_redirects
    if not redirects_path.is_file():
        return

    redirects = create_simple_redirects(create_graph(redirects_path))
    local_redirects = {}
    for source, target in redirects.items():
        if not target.startswith("https://"):
            local_redirects[source] = target
            continue

        docname = Path(source).with_suffix("").as_posix()
        if docname in app.env.found_docs:
            raise ExtensionError(
                f"External redirect would replace an article: {source}"
            )

        output = Path(app.builder.get_outfilename(docname))
        output.parent.mkdir(parents=True, exist_ok=True)
        url = escape(target, quote=True)
        output.write_text(
            '<!doctype html>\n<html lang="en"><head><meta charset="utf-8">\n'
            f'<link rel="canonical" href="{url}">\n'
            "<script>\n"
            "const destination = new URL(document.querySelector('link[rel=canonical]').href);\n"
            "const { search, hash } = window.location;\n"
            "if (search) {\n"
            '  destination.search += (destination.search ? "&" : "?") + search.slice(1);\n'
            "}\n"
            "if (hash) destination.hash = hash;\n"
            "window.location.replace(destination.href);\n"
            "</script>\n"
            f'<noscript><meta http-equiv="refresh" content="0; url={url}"></noscript>\n'
            f'<title>Page moved</title></head><body><a href="{url}">'
            "Continue to the new page</a></body></html>\n",
            encoding="utf-8",
        )

    app.config.rediraffe_redirects = local_redirects


def setup(app):
    # Resolve redirect chains and remove external targets before Rediraffe runs.
    app.connect("build-finished", write_external_redirects, priority=400)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
