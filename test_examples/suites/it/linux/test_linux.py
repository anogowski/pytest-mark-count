"""Provide a Linux integration-test collection example.

The test carries both integration and platform markers.

Steps
-----
1. Define a test marked ``it`` and ``linux``.
"""

import pytest


class Test_Linux:
	"""Group Linux integration-test examples.

	The class contains a test with integration and Linux markers.

	Steps
	-----
	1. Expose the marked test for collection.
	"""

	@pytest.mark.it
	@pytest.mark.linux
	def test_i_linux(self) -> None:
		"""Provide a Linux integration-test example.

		The empty test demonstrates counting two markers.

		Steps
		-----
		1. Complete without raising an exception.
		"""
		pass
