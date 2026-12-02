# SPDX-License-Identifier: Apache-2.0

from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # Python 3.10
    import tomli as tomllib


REPOSITORY_ROOT = Path(__file__).resolve().parent.parent
PACKAGE_PROJECTS = {
    "utils": "packages/aces-amf-utils/pyproject.toml",
    "lib": "packages/aces-amf-lib/pyproject.toml",
    "transforms": "packages/aces-transforms/pyproject.toml",
    "common": "packages/aces-common/pyproject.toml",
}
PACKAGE_VERSIONS = {
    name: tomllib.loads((REPOSITORY_ROOT / path).read_text(encoding="utf-8"))["project"]["version"]
    for name, path in PACKAGE_PROJECTS.items()
}

project = "AMF Reference Library"
copyright = "Contributors to the ACES Project"
rst_prolog = "\n".join(
    f".. |{name}_version| replace:: {version}" for name, version in PACKAGE_VERSIONS.items()
)

extensions = [
    "myst_parser",
    "sphinx.ext.autodoc",
    "sphinx.ext.autosummary",
    "sphinx.ext.napoleon",
    "sphinx_click",
]

html_theme = "basic"
html_title = "AMF Reference Library"
templates_path = ["_templates"]
html_static_path = ["_static"]
html_css_files = ["acescentral-theme-v3.css"]
html_js_files = ["custom.js"]
html_sidebars = {"**": []}

autosummary_generate = True
autodoc_typehints = "description"
autodoc_member_order = "bysource"

exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]
