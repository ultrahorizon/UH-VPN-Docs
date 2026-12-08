# Configuration file for the Sphinx documentation builder.
#
# This file only contains a selection of the most common options. For a full
# list see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os

from sphinx import addnodes
from sphinx.environment.adapters.toctree import _resolve_toctree


# -- Project information -----------------------------------------------------

project = 'UH VPN'
copyright = '2026, Ultra Horizon Ltd'
author = 'Ultra Horizon Ltd'

# The full version, including alpha/beta/rc tags
release = '3.0.0'
version = release


# -- General configuration ---------------------------------------------------

# Add any Sphinx extension module names here, as strings. They can be
# extensions coming with Sphinx (named 'sphinx.ext.*') or your custom
# ones.
extensions = [
    'sphinx_reredirects',
]

# Add any paths that contain templates here, relative to this directory.
templates_path = ['_templates']

# List of patterns, relative to source directory, that match files and
# directories to ignore when looking for source files.
# This pattern also affects html_static_path and html_extra_path.
exclude_patterns = []


# -- Options for HTML output -------------------------------------------------

# The theme to use for HTML and HTML Help pages.  See the documentation for
# a list of builtin themes.
#
html_theme = 'sphinx_rtd_theme'

# Add any paths that contain custom static files (such as style sheets) here,
# relative to this directory. They are copied after the builtin static files,
# so a file named "default.css" will overwrite the builtin "default.css".
html_static_path = ['_static']

# Match uh-vpn.com: dark theme, website navbar and footer (see _templates)
html_css_files = ['css/uhvpn.css']
pygments_style = 'github-dark'
html_theme_options = {
    'display_version': False,
    'prev_next_buttons_location': 'bottom',
}

# Don't show created using sphinx
html_show_sphinx = False

# Use custom favicon
html_favicon = '_static/favicon.png'

# Set page title
html_title = 'UH VPN'


# -- Redirects for moved pages -----------------------------------------------

_MOVED = {
    'clients/': 'user/',
    'website/': 'admin/management/',
    'setup-guides/': 'admin/setup/',
    'servers/': 'admin/servers/',
}

# Pages before the user/admin split; apps and uh-vpn.com link to some of these
_OLD_DOCS = """
clients/index clients/android/index clients/android/adding-profile
clients/android/deleting-profile clients/android/network clients/ios/index
clients/ios/adding-profile clients/ios/deleting-profile clients/ios/network
clients/linux/index clients/macos/index clients/macos/adding-profile
clients/macos/deleting-profile clients/macos/network clients/windows/index
clients/windows/installation
website/index website/accounts website/devices/index website/devices/creating
website/devices/deleting website/devices/export website/groups/index
website/groups/admins website/groups/billing website/groups/creating
website/groups/deleting website/groups/editing website/people/index
website/people/creating website/people/deleting website/people/editing
website/servers/index website/servers/api-tokens website/servers/creating
website/servers/custom-crypto website/servers/deleting website/servers/dualstack
website/servers/editing website/servers/inter-client website/servers/split-routing
setup-guides/index setup-guides/aws setup-guides/ubuntu
setup-guides/digital-ocean/index setup-guides/digital-ocean/private-network
servers/index servers/adding-servers servers/installation servers/logging
servers/removing-servers servers/upgrading
""".split()


def _redirect(old, new):
    # Relative, as RTD serves the docs under /en/latest/
    return '../' * old.count('/') + new + '.html'


def _new_docname(old):
    for prefix, new in _MOVED.items():
        if old.startswith(prefix):
            return new + old[len(prefix):]


redirects = {old: _redirect(old, _new_docname(old)) for old in _OLD_DOCS}
redirects['security'] = _redirect('security', 'admin/security')
# Pages renamed within user/ or admin/ go here, e.g. redirects['clients/ios/network'] = _redirect(...)
redirects.update({
    'clients/android/adding-profile': '../../user/android/index.html#add-a-profile',
    'clients/android/deleting-profile': '../../user/android/index.html#remove-a-profile',
    'clients/android/network': '../../user/android/index.html#connect',
    'clients/ios/adding-profile': '../../user/ios/index.html#add-a-profile',
    'clients/ios/deleting-profile': '../../user/ios/index.html#remove-a-profile',
    'clients/ios/network': '../../user/ios/index.html#connect',
    'clients/macos/adding-profile': '../../user/macos/index.html#add-a-profile',
    'clients/macos/deleting-profile': '../../user/macos/index.html#remove-a-profile',
    'clients/macos/network': '../../user/macos/index.html#connect',
    'clients/windows/installation': '../../user/windows/index.html',
    'setup-guides/index': '../admin/index.html',
    'setup-guides/aws': '../admin/setup/cloud.html#amazon-ec2',
    'setup-guides/digital-ocean/index': '../../admin/setup/cloud.html#digitalocean',
    'setup-guides/digital-ocean/private-network': '../../admin/setup/cloud.html#reach-a-private-network',
    'website/groups/index': '../../admin/management/groups.html',
    'website/groups/creating': '../../admin/management/groups.html#get-a-group',
    'website/groups/editing': '../../admin/management/groups.html#name-timeout-and-branding',
    'website/groups/admins': '../../admin/management/groups.html#administrators',
    'website/groups/billing': '../../admin/management/groups.html#licence-and-limits',
    'website/groups/deleting': '../../admin/management/groups.html#delete-a-group',
    'website/people/index': '../../admin/management/people.html',
    'website/people/creating': '../../admin/management/people.html#add-a-person',
    'website/people/editing': '../../admin/management/people.html#edit-a-person',
    'website/people/deleting': '../../admin/management/people.html#remove-a-person',
    'website/devices/index': '../../admin/management/devices.html',
    'website/devices/creating': '../../admin/management/devices.html#add-a-device',
    'website/devices/deleting': '../../admin/management/devices.html#delete-a-device',
    'website/devices/export': '../../admin/management/devices.html#download-an-openvpn-profile',
    'website/servers/index': '../../admin/management/servers.html',
    'website/servers/creating': '../../admin/management/servers.html#add-a-server',
    'website/servers/api-tokens': '../../admin/management/servers.html#api-token',
    'website/servers/editing': '../../admin/management/servers.html#edit-a-server',
    'website/servers/deleting': '../../admin/management/servers.html#delete-a-server',
    'website/servers/split-routing': '../../admin/management/network.html#split-routing',
    'website/servers/dualstack': '../../admin/management/network.html#routed-ipv6',
    'website/servers/inter-client': '../../admin/management/network.html#block-traffic-between-devices',
    'website/servers/custom-crypto': '../../admin/management/network.html#custom-cryptography',
    'servers/installation': '../admin/servers/index.html#install',
    'servers/adding-servers': '../admin/servers/index.html#add-or-remove-an-instance',
    'servers/removing-servers': '../admin/servers/index.html#add-or-remove-an-instance',
    'servers/upgrading': '../admin/servers/index.html#upgrade',
    'servers/logging': '../admin/servers/index.html#check-logs',
})

# A redirect would overwrite a page that hasn't moved yet
redirects = {old: new for old, new in redirects.items() if not os.path.exists(f'{old}.rst')}


# -- Sidebar per guide -------------------------------------------------------

_GUIDES = ('user/index', 'admin/index')


def _guide_for(env, docname):
    """The guide index a page sits under, following the toctree up to the root."""
    parents = {child: parent for parent, children in env.toctree_includes.items() for child in children}
    seen = set()
    while docname and docname not in _GUIDES and docname not in seen:
        seen.add(docname)
        docname = parents.get(docname)
    return docname if docname in _GUIDES else None


def _guide_sidebar(app, pagename, templatename, context, doctree):
    """User pages show only the user guide in the sidebar, admin pages only the admin guide."""
    guide = _guide_for(app.env, pagename)
    if not guide:
        return

    def toctree(collapse=True, maxdepth=0, includehidden=True, titles_only=False, **kwargs):
        resolved = [
            _resolve_toctree(app.env, pagename, app.builder, node, prune=True, maxdepth=int(maxdepth),
                             titles_only=titles_only, collapse=collapse, includehidden=includehidden)
            for node in app.env.get_doctree(guide).findall(addnodes.toctree)
        ]
        resolved = [node for node in resolved if node is not None]
        if not resolved:
            return ''
        for node in resolved[1:]:
            resolved[0].extend(node.children)
        return app.builder.render_partial(resolved[0])['fragment']

    context['toctree'] = toctree
    context['uh_guide'] = guide
    context['uh_guide_title'] = app.env.titles[guide].astext()


def setup(app):
    app.connect('html-page-context', _guide_sidebar)
