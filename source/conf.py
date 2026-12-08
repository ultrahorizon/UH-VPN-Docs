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

# Old URLs of moved or merged pages, relative to the old page
redirects = {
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
