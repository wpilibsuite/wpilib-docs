from datetime import datetime
from textwrap import indent
from urllib.parse import quote, unquote

import markdown2
from bs4 import BeautifulSoup
from docutils import nodes
from docutils.parsers.rst import directives
from docutils.statemachine import StringList
from sphinx.errors import ExtensionError
from sphinx.util import requests
from sphinx.util.docutils import SphinxDirective, switch_source_input

PLATFORMS = {
    "Windows": [
        ("windows-x64", ("Windows", "x64"), "Windows (x64)"),
        ("windows-arm64", ("Windows", "Arm64"), "Windows (Arm64)"),
    ],
    "macOS": [
        ("macos-arm64", ("macOS", "Arm"), "macOS (Apple Silicon)"),
        ("macos-intel", ("macOS", "Intel"), "macOS (Intel)"),
    ],
    "Linux": [
        ("linux-x64", ("Linux", "x64"), "Linux (x64)"),
        ("linux-arm64", ("Linux", "Arm64"), "Linux (Arm64)"),
    ],
}


def _fetch_listing(url):
    resp = requests.get(url)
    resp.raise_for_status()
    rows = []
    for tr in BeautifulSoup(resp.text, "html.parser").find_all("tr"):
        tds = tr.find_all("td")
        if len(tds) < 3:
            continue
        a = tds[0].find("a")
        name = (
            unquote(a["href"]).removeprefix("./").lstrip("/")
            if a and a.get("href")
            else tds[0].get_text(strip=True)
        )
        if (
            name
            and not name.startswith("..")
            and not name.endswith("/")
            and "?" not in name
        ):
            rows.append((name, tds[2].get_text(strip=True)))
    return rows


class WpilibRelease(SphinxDirective):
    has_content = True
    required_arguments = 1
    final_argument_whitespace = True
    option_spec = {
        "no-release-notes": directives.flag,
        "no-github-link": directives.flag,
    }

    def run(self):
        version = self.arguments[0]
        release = requests.get(
            f"https://api.github.com/repos/wpilibsuite/allwpilib/releases/tags/{version}"
        )
        release.raise_for_status()
        data = release.json()

        cf_folder = f"https://packages.wpilib.org/installer/{version}"
        entries = _fetch_listing(f"{cf_folder}/")

        cols = []
        for os_name, specs in PLATFORMS.items():
            btns = []
            for pid, tokens, label in specs:
                match = next(
                    ((f, s) for f, s in entries if all(t in f for t in tokens)), None
                )
                if not match:
                    if pid != "windows-arm64":
                        raise ExtensionError(f"No installer for {pid} in {cf_folder}/")
                    continue
                btns.append(
                    f".. button-link:: {cf_folder}/{quote(match[0], safe='')}\n"
                    f"   :color: primary\n   :shadow:\n   :align: center\n"
                    f"   :expand:\n   :outline:\n"
                    f"   :class: sd-mb-1 wpilibrelease-btn wpilibrelease-id-{pid}\n\n"
                    f"   {label} - {match[1]}"
                )
            if btns:
                cols.append(
                    f".. grid-item::\n\n   **{os_name}**\n\n"
                    + indent("\n\n".join(btns), "   ")
                )

        published = datetime.strptime(
            data["published_at"], "%Y-%m-%dT%H:%M:%SZ"
        ).strftime("%B %d, %Y")
        chunks = (data.get("body") or "").replace("\r", "").split("```")
        for i in range(1, len(chunks), 2):
            chunks[i] = chunks[i].strip("\n").replace("\n", "<br>")
        notes_html = markdown2.markdown("```".join(chunks)).replace(
            "&lt;br&gt;", "<br>"
        )

        gh_rst = (
            ""
            if "no-github-link" in self.options
            else f"\n\n      `Release on GitHub <{data['html_url']}>`_"
        )
        notes_rst = (
            ""
            if "no-release-notes" in self.options
            else f"\n\n.. dropdown:: Release Notes\n\n   .. raw:: html\n\n{indent(notes_html, '      ', lambda _: True)}"
        )
        grid_rst = indent(
            ".. grid:: 1 1 3 3\n   :gutter: 2\n   :padding: 0\n   :margin: 0\n\n"
            + indent("\n\n".join(cols), "   "),
            "         ",
        )
        rst = (
            ".. card::\n"
            "   :class-header: sd-bg-info sd-text-white\n"
            "   :class-card: wpilibrelease\n\n"
            f"   .. card-header::\n\n      **WPILib Installer — {data['name']}**\n\n"
            f"   Released {published}. Download directly for your platform below.\n\n"
            "   .. container:: wpilibrelease-mirror-note sd-d-none sd-text-muted sd-fs-6\n\n"
            "      Using the WPI Artifactory mirror because packages.wpilib.org could not be reached.\n\n"
            "   .. card-footer::\n\n"
            "      .. dropdown:: Show all downloads\n"
            "         :open:\n"
            "         :class-container: wpilibrelease-all\n"
            "         :class-body: sd-px-1 sd-py-2\n\n"
            f"{grid_rst}{gh_rst}{notes_rst}\n"
        )

        sl = StringList()
        for i, line in enumerate(rst.splitlines()):
            sl.append(line, "wpilibrelease_auto_generated.rst", i)
        with switch_source_input(self.state, sl):
            node = nodes.section(sl)
            self.state.nested_parse(sl, 0, node)
            return node.children


def setup(app):
    directives.register_directive("wpilibrelease", WpilibRelease)
    app.add_js_file("js/wpilib-release.js")
    return {"parallel_read_safe": True, "parallel_write_safe": False}
