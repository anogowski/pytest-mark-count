"""Configure pytest plugin testing fixtures.

Enable pytest's temporary-project fixture for plugin integration tests.

Steps
-----
1. Load the pytester plugin.
"""

pytest_plugins = "pytester"
