"""
RABEL - Recidive Active Brain Environment Layer
================================================

This is an alias package for `mcp-server-rabel`.

Install with: pip install rabel
Or directly: pip install mcp-server-rabel

For MCP server usage, use: mcp-server-rabel
For Python API, import from here.

Part of HumoticaOS - One love, one fAmIly!
"""

# Re-export everything from mcp-server-rabel
try:
    from mcp_server_rabel import *
    from mcp_server_rabel import __version__
except ImportError:
    __version__ = "0.3.2"

__all__ = ["__version__"]
