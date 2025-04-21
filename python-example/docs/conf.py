import os, sys
sys.path.insert(0, os.path.abspath('../src'))
project = "Example Package"
extensions = ["sphinx.ext.autodoc","sphinx.ext.napoleon","sphinx_autodoc_typehints"]
html_theme = "sphinx_rtd_theme"
