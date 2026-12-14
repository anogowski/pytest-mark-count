"""Provide a Windows integration-test collection example.

The test carries both integration and platform markers.

Steps
-----
1. Define a test marked ``it`` and ``windows``.
"""

import pytest


class Test_Windows:
	"""Group Windows integration-test examples.

	The class contains a test with integration and Windows markers.

	Steps
	-----
	1. Expose the marked test for collection.
	"""

	@pytest.mark.it
	@pytest.mark.windows
	def test_i_windows(self) -> None:
		"""Provide a Windows integration-test example.

		The empty test demonstrates counting two markers.

		Steps
		-----
		1. Complete without raising an exception.
		"""
		pass
