# Configuration file for the Sphinx documentation builder.
#
# This file only contains a selection of the most common options. For a full
# list see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Path setup --------------------------------------------------------------

# If extensions (or modules to document with autodoc) are in another directory,
# add these directories to sys.path here. If the directory is relative to the
# documentation root, use os.path.abspath to make it absolute, like shown here.
#
# import os
# import sys
# sys.path.insert(0, os.path.abspath('.'))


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

# Old URLs of merged admin pages (sphinx-reredirects; targets are relative to the old page)
redirects = {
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
}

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
