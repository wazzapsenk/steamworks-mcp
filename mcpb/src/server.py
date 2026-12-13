"""Entry point of the Claude Desktop extension: runs the steamworks-mcp server from PyPI over stdio."""

import sys

from steamworks_mcp.__main__ import main

sys.exit(main([]))
