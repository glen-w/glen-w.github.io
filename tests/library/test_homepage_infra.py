#!/usr/bin/env python3
"""
Contract tests for homepage / chrome infra (canonical, socials, script gating,
featured publications). Static file assertions — no Jekyll, no network.
"""

import re
from pathlib import Path

import pytest
import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG = PROJECT_ROOT / '_config.yml'
SOCIALS = PROJECT_ROOT / '_data' / 'socials.yml'
SCRIPTS = PROJECT_ROOT / '_includes' / 'scripts.liquid'
FIGURE = PROJECT_ROOT / '_includes' / 'figure.liquid'
DEFAULT = PROJECT_ROOT / '_layouts' / 'default.liquid'
HEADER = PROJECT_ROOT / '_includes' / 'header.liquid'
FOOTER = PROJECT_ROOT / '_includes' / 'footer.liquid'
ABOUT = PROJECT_ROOT / '_layouts' / 'about.liquid'
BIB_HOME = PROJECT_ROOT / '_layouts' / 'bib_home.liquid'
SELECTED = PROJECT_ROOT / '_includes' / 'selected_papers_home.liquid'
PLUGIN = PROJECT_ROOT / '_plugins' / 'homepage_publications.rb'
BLOG = PROJECT_ROOT / '_pages' / 'blog.md'
DROPDOWN = PROJECT_ROOT / '_pages' / 'dropdown.md'
SITEMAP = PROJECT_ROOT / '_pages' / 'sitemap.md'
CREATIVE = PROJECT_ROOT / '_pages' / 'creative.md'
LIBRARY = PROJECT_ROOT / '_pages' / 'library.md'
GALLERY = PROJECT_ROOT / '_includes' / 'library' / 'gallery.liquid'
CNAME = PROJECT_ROOT / 'CNAME'
PAPERS = PROJECT_ROOT / '_bibliography' / 'papers.bib'


def _front_matter(path: Path) -> dict:
    text = path.read_text(encoding='utf-8')
    assert text.startswith('---'), f'{path} missing front matter'
    return yaml.safe_load(text.split('---', 2)[1]) or {}


def _selected_entries(bib_text: str) -> list[tuple[str, int]]:
    """Return (key, year) for entries with selected = {true}."""
    entries = []
    for block in re.split(r'\n(?=@)', bib_text):
        if 'selected = {true}' not in block and 'selected={true}' not in block:
            continue
        key_match = re.search(r'@\w+\{([^,]+),', block)
        year_match = re.search(r'\byear\s*=\s*\{?(\d{4})\}?', block, re.I)
        if key_match and year_match:
            entries.append((key_match.group(1).strip(), int(year_match.group(1))))
    return entries


@pytest.mark.library
class TestSeoContracts:
    def test_site_url_is_custom_domain(self):
        config = CONFIG.read_text(encoding='utf-8')
        assert re.search(r'^url:\s*https://glenwright\.earth\b', config, re.M)

    def test_cname_file(self):
        assert CNAME.read_text(encoding='utf-8').strip() == 'glenwright.earth'

    def test_description_present(self):
        config = yaml.safe_load(CONFIG.read_text(encoding='utf-8'))
        description = (config.get('description') or '').strip()
        assert 'Glen Wright' in description
        assert 'researcher' in description.lower()

    def test_researchgate_is_slug_not_url(self):
        socials = SOCIALS.read_text(encoding='utf-8')
        active = re.search(r'^research_gate_profile:\s*(\S+)', socials, re.M)
        assert active is None, active.group(1) if active else ''
        commented = re.search(r'^# research_gate_profile:\s*(\S+)', socials, re.M)
        assert commented, 'research_gate_profile comment missing'
        assert commented.group(1) == 'Glen-Wright'

    def test_sitemap_page_exists(self):
        fm = _front_matter(SITEMAP)
        assert fm.get('permalink') == '/sitemap/'
        body = SITEMAP.read_text(encoding='utf-8')
        assert '/sitemap.xml' in body
        assert '/library/' in body


@pytest.mark.library
class TestScriptGating:
    def test_math_masonry_zoom_are_opt_in(self):
        src = SCRIPTS.read_text(encoding='utf-8')
        assert 'site.enable_math and page.math' in src
        assert 'site.enable_masonry and page.masonry' in src
        assert 'site.enable_medium_zoom and page.medium_zoom' in src

    def test_ga_not_double_initialized(self):
        src = SCRIPTS.read_text(encoding='utf-8')
        assert "gtag('config'" not in src
        assert 'google-analytics-setup.js' in src
        assert 'googletagmanager.com/gtag/js' in src

    def test_creative_and_library_enable_needed_libs(self):
        creative = _front_matter(CREATIVE)
        library = _front_matter(LIBRARY)
        assert creative.get('masonry') is True
        assert creative.get('medium_zoom') is True
        assert library.get('medium_zoom') is True

    def test_figure_srcset_has_no_trailing_comma(self):
        src = FIGURE.read_text(encoding='utf-8')
        assert 'unless forloop.last' in src
        assert 'webp {{ i }}w,{% endfor %}' not in src


@pytest.mark.library
class TestHomepageChrome:
    def test_main_landmark_and_skip_link(self):
        default = DEFAULT.read_text(encoding='utf-8')
        header = HEADER.read_text(encoding='utf-8')
        assert '<main id="main-content"' in default
        assert 'Skip to main content' in header
        assert 'href="#main-content"' in header

    def test_about_has_webp_portrait(self):
        about = ABOUT.read_text(encoding='utf-8')
        assert 'about-identity' not in about
        assert 'Portrait of Glen Wright' in about
        assert 'prof_pic-800.webp' in about or "-800.webp" in about

    def test_blog_in_nav_and_overflow_labeled(self):
        assert _front_matter(BLOG).get('nav') is False
        dropdown = _front_matter(DROPDOWN)
        assert dropdown.get('title') == '⦿'
        children = dropdown.get('children') or []
        child_titles = [c.get('title') for c in children if isinstance(c, dict)]
        assert 'code' not in child_titles
        assert 'services' not in child_titles
        assert 'blog' not in child_titles
        services = _front_matter(PROJECT_ROOT / '_pages' / 'services.md')
        code = _front_matter(PROJECT_ROOT / '_pages' / 'repositories.md')
        assert services.get('nav') is False
        assert code.get('nav') is True
        assert code.get('nav_order') < _front_matter(CREATIVE).get('nav_order') < dropdown.get('nav_order')

    def test_footer_utility_links(self):
        footer = FOOTER.read_text(encoding='utf-8')
        assert 'footer-links' in footer
        assert "/library/" in footer
        assert "/projects/" in footer
        assert "/cv/" in footer
        assert 'mailto:' in footer


@pytest.mark.library
class TestHomepagePublications:
    def test_plugin_and_include_wired(self):
        plugin = PLUGIN.read_text(encoding='utf-8')
        include = SELECTED.read_text(encoding='utf-8')
        config = yaml.safe_load(CONFIG.read_text(encoding='utf-8'))
        hp = config.get('homepage_publications') or {}
        assert hp.get('max') == 10
        assert 'must_show' not in hp
        assert 'homepage_bibliography' in include
        assert '/library/' in include
        assert 'shuffle' not in plugin
        assert 'must_show' not in plugin
        assert 'selected.take(max)' in plugin

    def test_bib_dedupe_plugin_wired(self):
        dedupe = (PROJECT_ROOT / '_plugins' / 'dedupe_bibliography.rb').read_text(
            encoding='utf-8'
        )
        gitignore = (PROJECT_ROOT / '.gitignore').read_text(encoding='utf-8')
        assert 'dedupe_content' in dedupe
        assert 'papers.deduped.bib' in dedupe
        assert 'duplicate entry' in dedupe
        assert 'citation key collision' in dedupe
        assert 'papers.deduped.bib' in gitignore


    def test_abstracts_use_details(self):
        bib_home = BIB_HOME.read_text(encoding='utf-8')
        assert '<details class="abstract-details">' in bib_home
        assert '<summary>Abstract</summary>' in bib_home

    def test_selected_pool_supports_ten_newest(self):
        entries = _selected_entries(PAPERS.read_text(encoding='utf-8'))
        unique = {key: year for key, year in entries}
        assert len(unique) >= 10
        newest = sorted(unique.items(), key=lambda item: (-item[1], item[0]))[:10]
        years = [year for _, year in newest]
        assert years[0] >= years[-1]
        assert years[0] >= 2022


@pytest.mark.library
class TestLibraryIndexShell:
    def test_library_index_is_json_catalog_shell(self):
        src = LIBRARY.read_text(encoding='utf-8')
        assert '{% bibliography' not in src
        assert 'selected_papers' not in src
        assert 'bib_search' not in src
        assert "/assets/js/library.js" in src
        assert "/assets/json/library.json" in src
        assert "/assets/json/library-details.json" in src
        assert 'bust_file_cache' in src
        assert 'site.data.library_selected' in src
        assert 'id="libraryApp"' in src
        assert 'aria-live="polite"' in src

    def test_item_gallery_shows_webp_and_links_original(self):
        src = GALLERY.read_text(encoding='utf-8')
        assert '-800.webp' in src
        assert 'data-original' in src
        assert 'library-gallery-original' in src
        assert 'img.dataset.original' in src
        assert 'library-gallery-original' in src
        assert 'e.preventDefault()' in src

    def test_type_badge_hover_matches_tag_fill(self):
        src = LIBRARY.read_text(encoding='utf-8')
        main_scss = (PROJECT_ROOT / 'assets' / 'css' / 'main.scss').read_text(encoding='utf-8')
        assert '.library-filters .filter-tags .badge.badge-light:hover' in src
        assert 'border-color: var(--global-theme-color)' in src
        assert '.publications .item-type-and-roles .badge:hover' in main_scss
        assert 'border-color: var(--global-theme-color) !important' in main_scss

    def test_library_thumbs_use_contain_not_cover(self):
        library = LIBRARY.read_text(encoding='utf-8')
        scss = (PROJECT_ROOT / '_sass' / '_library-item.scss').read_text(encoding='utf-8')
        js = (PROJECT_ROOT / 'assets' / 'js' / 'library.js').read_text(encoding='utf-8')
        preview_block = library.split('.publications img.preview {', 1)[1].split('}', 1)[0]
        assert 'object-fit: contain' in preview_block
        assert 'object-fit: cover' not in preview_block
        assert 'aspect-ratio: 3 / 4' in preview_block
        assert 'img.height = 107' in js
        assert '.library-thumbnail' in scss
        assert 'object-fit: contain' in scss
        assert 'object-fit: cover' not in scss
        assert '.library-materials-thumb' in scss

    def test_library_js_jump_retries_and_exact_type_match(self):
        src = (PROJECT_ROOT / 'assets' / 'js' / 'library.js').read_text(encoding='utf-8')
        assert 'fa-cart-shopping' in src
        assert 'sameHref(item.url, item.shop)' in src
        assert 'sameHref(item.url, item.doi)' in src
        assert 'Open DOI' not in src
        assert 'fa-search' not in src
        assert 'jumpToHash({ retry: true })' in src
        assert 'function jumpToHash({ retry = false } = {})' in src
        assert 'textContent = "selected publications"' in src
        assert '(item.type || "") !== state.type' in src
        assert 'state.role && !(item.roles || []).includes(state.role)' in src
        assert 'function syncFilterBadges()' in src
        assert 'setTimeout(filterItems(searchTerm), 300)' not in src


@pytest.mark.library
class TestCumulativeBadgeFilters:
    """Contracts for AND type+role filters, toggle-off, and opposite-set greying."""

    def test_js_holds_independent_type_and_role_with_toggle(self):
        src = (PROJECT_ROOT / 'assets' / 'js' / 'library.js').read_text(encoding='utf-8')
        assert 'type: null,' in src
        assert 'role: null,' in src
        assert 'if (state[key] === value) state[key] = null;' in src
        assert 'else state[key] = value;' in src
        assert 'chip.disabled = unavailable;' in src
        assert 'if (chip.disabled) return;' in src
        # Type/role must clear search text, not copy the badge label into it.
        apply_block = src.split('function applyChip(', 1)[1].split('function clearFilters', 1)[0]
        assert 'if (els.search) els.search.value = "";' in apply_block
        assert 'if (els.search) els.search.value = value;' in apply_block
        type_role_arm = apply_block.split('if (kind === "type" || kind === "role")', 1)[1]
        assert 'els.search.value = "";' in type_role_arm.split('return;', 1)[0]
        assert 'els.search.value = value;' not in type_role_arm.split('return;', 1)[0]

    def test_unavailable_badge_styles_present(self):
        src = LIBRARY.read_text(encoding='utf-8')
        assert '.library-filters .filter-tags button.is-unavailable' in src
        assert 'cursor: not-allowed' in src
        assert 'opacity: 0.4' in src

    def test_catalog_intersection_matches_conference_organiser(self):
        import json

        catalog = json.loads(
            (PROJECT_ROOT / 'assets' / 'json' / 'library.json').read_text(encoding='utf-8')
        )
        items = catalog['items']

        def matches(item, typ=None, role=None):
            # Mirror library.js facet filtering: nocount items are omitted.
            if item.get('nocount'):
                return False
            if typ and (item.get('type') or '') != typ:
                return False
            if role and role not in (item.get('roles') or []):
                return False
            return True

        both = [i for i in items if matches(i, typ='Conference', role='organiser')]
        conf_only = [i for i in items if matches(i, typ='Conference')]
        org_only = [i for i in items if matches(i, role='organiser')]
        assert len(both) >= 1
        assert len(both) < len(conf_only)
        assert len(both) < len(org_only)
        # Opposite-set greying: some types have zero organisers.
        types = {i.get('type') for i in items if i.get('type') and not i.get('nocount')}
        zero_org_types = [
            t for t in types if not any(matches(i, typ=t, role='organiser') for i in items)
        ]
        assert zero_org_types
        # Sibling types that share organiser stay available for switching.
        other_org_types = {
            i.get('type') for i in org_only if i.get('type') and i.get('type') != 'Conference'
        }
        assert other_org_types

    def test_facet_filters_omit_nocount_items(self):
        import json

        catalog = json.loads(
            (PROJECT_ROOT / 'assets' / 'json' / 'library.json').read_text(encoding='utf-8')
        )
        quoted = [
            i for i in catalog['items'] if 'quoted' in (i.get('roles') or [])
        ]
        countable = [i for i in quoted if not i.get('nocount')]
        assert any(i.get('nocount') for i in quoted)
        assert len(countable) == len(quoted) - 1
        src = (PROJECT_ROOT / 'assets' / 'js' / 'library.js').read_text(encoding='utf-8')
        assert 'facetActive && !countsTowardFilters(item)' in src
