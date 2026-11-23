# this_file: src_docs/print_guide.py
"""Build the combined guide inside the normal Fly page-rendering pipeline."""

from importlib.resources import files as package_files

from mkdocs.config.defaults import MkDocsConfig
from mkdocs.structure.files import File, Files
from mkdocs.structure.nav import Navigation
from mkdocs.structure.pages import Page
from mkdocs_print_site_plugin.renderer import Renderer


def on_files(files: Files, config: MkDocsConfig) -> None:
    """Serve the pinned print renderer's native MaterialX assets."""
    resources = package_files("mkdocs_print_site_plugin")
    for path in (
        "css/print-site.css",
        "css/print-site-materialx.css",
        "js/print-site.js",
    ):
        files.append(
            File.generated(config, path, content=resources.joinpath(path).read_bytes())
        )


def on_page_context(
    context: dict, page: Page, config: MkDocsConfig, nav: Navigation
) -> None:
    """Combine the rendered chapters in navigation order before applying the theme."""
    if page.file.src_uri != "print_page.md":
        return
    for chapter in nav.pages:
        chapter.html = chapter.content
    renderer = Renderer(
        {
            "add_table_of_contents": True,
            "toc_title": "Contents",
            "toc_depth": 3,
            "enumerate_headings": True,
            "enumerate_figures": True,
        },
        mkdocs_config=config,
        print_page=page,
    )
    renderer.items = nav.items
    html, page.toc = renderer.write_combined()
    # print-site rewrites the Topics link to the site root as "#.".
    page.content = html.replace(' loading="lazy"', "").replace(
        'href="#."', 'href="#index"'
    )
