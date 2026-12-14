"""Count pytest markers during test collection.

The plugin registers command-line options and stores collection counts in
pytest-metadata.

Steps
-----
1. Register the plugin and its options with pytest.
2. Count markers as items are collected.
3. Publish the counts after collection.
"""

import logging
from enum import Enum
from pathlib import Path

import pytest
from pytest import Item
from pytest_metadata.plugin import metadata_key


def _parse_boolean(value: str) -> bool:
	"""Parse a string option as a boolean.

	Accept case-insensitive boolean words and numeric forms after trimming
	whitespace.

	Steps
	-----
	1. Normalize the input string.
	2. Return its boolean value or reject an unsupported value.

	Parameters
	----------
	value
	    One of ``true``, ``false``, ``1``, ``0``, ``yes``, or ``no``.

	Returns
	-------
	result :
	    The parsed boolean value.

	Raises
	------
	ValueError
	    If the value is not a supported boolean string.
	"""
	normalized = value.strip().lower()
	if normalized in {"true", "1", "yes"}:
		return True
	if normalized in {"false", "0", "no"}:
		return False
	raise ValueError("Expected true or false")


def pytest_addoption(parser: pytest.Parser) -> None:
	"""Add mark-count command-line options to pytest.

	Register the marker selection and metadata layout options.

	Steps
	-----
	1. Create the mark-count option group.
	2. Register the marker selection and separation options.

	Parameters
	----------
	parser
	    Parser used to register pytest command-line options.
	"""
	group = parser.getgroup("mark-count")
	group.addoption(
		"--mark-count",
		action="store",
		dest="count_markers",
		default=None,
		help=(
			"Set markers to count (Space Delimited).\n"
			"Reports marked, unmarked, unique, and total tests.\n"
			'ex: --mark-count="it vt"'
		),
	)
	group.addoption(
		"--mark-count-sep",
		action="store",
		dest="separate_markers",
		default=True,
		type=_parse_boolean,
		help=(
			"Separate markers dict into individual metadata keys\n"
			"ex: --mark-count-sep=False"
		),
	)


def pytest_load_initial_conftests(
	early_config: pytest.Config,
	parser: pytest.Parser,
) -> None:
	"""Register the mark-count plugin during pytest initialization.

	Attach a counter before test collection starts.

	Steps
	-----
	1. Initialize a counter using the early configuration.
	2. Register it with pytest's plugin manager.

	Parameters
	----------
	early_config
	    Early pytest configuration object.
	parser
	    Parser supplied by pytest.
	"""
	mark_count_plugin = MarkCountPlugin(early_config)
	early_config.pluginmanager.register(mark_count_plugin)


class DefaultMarkers(str, Enum):
	"""Define the metadata keys used by the plugin.

	These keys identify total, marked, unmarked, and searched-marker counts.

	Steps
	-----
	1. Associate each count category with its metadata key.
	"""

	TOTAL = "total_found_items"
	MARK = "marked_found_items"
	UNMARK = "unmarked_found_items"
	SINGLE_FOUND_MARK = "single_marked_found_items"
	MULTI_FOUND_MARK = "multi_marked_found_items"
	UNIQUE_SEARCH_MARK = "unique_marked_searched_items"
	SINGLE_SEARCH_MARK = "single_marked_searched_items"
	MULTI_SEARCH_MARK = "multi_marked_searched_items"

	def __repr__(self) -> str:
		"""Return the metadata key value.

		Use the string value when displaying count dictionaries.

		Steps
		-----
		1. Return the enum member's value.

		Returns
		-------
		result :
		    The metadata key.
		"""
		return f"{self.value}"


class MarkCountPlugin:
	"""Count collected tests and pytest markers.

	Keep counts per plugin instance and publish them as pytest metadata.

	Steps
	-----
	1. Initialize count categories and requested markers.
	2. Update counts for each collected item.
	3. Publish the counts when collection finishes.
	"""

	def __init__(self, config: pytest.Config) -> None:
		"""Initialize marker counts from pytest configuration.

		Read the selected markers from pytest options or invocation arguments.

		Steps
		-----
		1. Initialize the default count categories.
		2. Read requested markers and initialize their counts.

		Parameters
		----------
		config
		    Active pytest configuration.
		"""
		self.config = config
		self._search_markers: list[str] | None = None
		self._markers_count: dict[str | DefaultMarkers, int] = {}

		for marker in DefaultMarkers:
			self._markers_count[marker] = 0

		temp_markers = self.config.getoption("count_markers")
		if temp_markers is None:
			args = self.config.invocation_params.args
			for index, argument in enumerate(args):
				if argument == "--mark-count" and index + 1 < len(args):
					temp_markers = args[index + 1]
				elif argument.startswith("--mark-count="):
					temp_markers = argument.split("=", 1)[1]

		if isinstance(temp_markers, str):
			self._search_markers = temp_markers.split(" ")
			for marker in self._search_markers:
				self._markers_count[marker] = 0

	@property
	def markers_to_search_for(self) -> list[str] | None:
		"""Return the markers requested for counting.

		Return ``None`` when no marker selection was supplied.

		Steps
		-----
		1. Return the stored marker selection.

		Returns
		-------
		result :
		    The selected markers, or ``None``.
		"""
		return self._search_markers

	@property
	def mark_count_dict(self) -> dict[str | DefaultMarkers, int]:
		"""Return the current marker counts.

		The returned dictionary is the plugin's mutable count state.

		Steps
		-----
		1. Return the stored count dictionary.

		Returns
		-------
		result :
		    The current counts keyed by category or selected marker.
		"""
		return self._markers_count

	def pytest_itemcollected(self, item: Item) -> None:
		"""Update marker counts for a collected test item.

		Count all attached markers and each distinct selected marker on the item.

		Steps
		-----
		1. Count the item and categorize its attached markers.
		2. Count matches against the requested markers.

		Parameters
		----------
		item
		    Test item collected by pytest.
		"""
		self._markers_count[DefaultMarkers.TOTAL] += 1
		item_markers = [marker.name for marker in item.iter_markers()]

		if item_markers:
			self._markers_count[DefaultMarkers.MARK] += 1
		else:
			self._markers_count[DefaultMarkers.UNMARK] += 1

		if len(item_markers) == 1:
			self._markers_count[DefaultMarkers.SINGLE_FOUND_MARK] += 1
		elif len(item_markers) > 1:
			self._markers_count[DefaultMarkers.MULTI_FOUND_MARK] += 1

		if self._search_markers is not None:
			intersection = set(item_markers) & set(self._search_markers)
			if intersection:
				self._markers_count[DefaultMarkers.UNIQUE_SEARCH_MARK] += 1

			if len(intersection) == 1:
				self._markers_count[DefaultMarkers.SINGLE_SEARCH_MARK] += 1
			elif len(intersection) > 1:
				self._markers_count[DefaultMarkers.MULTI_SEARCH_MARK] += 1

			for name in intersection:
				self._markers_count[name] += 1

	def pytest_report_collectionfinish(
		self,
		config: pytest.Config,
		start_path: Path,
		items: list[Item],
	) -> str | list[str]:
		"""Store marker counts in pytest-metadata and report them.

		Store individual counts or a combined dictionary according to the
		separation option.

		Steps
		-----
		1. Record the selected marker string.
		2. Store the counts in the configured metadata layout.
		3. Return a collection summary.

		Parameters
		----------
		config
		    Active pytest configuration.
		start_path
		    Directory in which collection started; unused.
		items
		    Collected test items; unused.

		Returns
		-------
		result :
		    The collection-finish message for pytest.
		"""
		del start_path, items
		logging.debug("Preparing mark-count metadata")
		config.stash[metadata_key]["Searched_Markers"] = config.getoption(
			"count_markers"
		)

		if config.getoption("separate_markers"):
			for key, value in self._markers_count.items():
				config.stash[metadata_key][key] = value
		else:
			config.stash[metadata_key]["Marked_Dict"] = self._markers_count

		return f"Mark-Count: {self.mark_count_dict}"

	def query_markers_count(self, key: str | DefaultMarkers) -> int:
		"""Return the count associated with one marker key.

		Look up a default count category or a requested marker.

		Steps
		-----
		1. Retrieve the current count for the key.

		Parameters
		----------
		key
		    Marker key to query.

		Returns
		-------
		result :
		    The current count for the key.

		Raises
		------
		KeyError
		    If the key is not present in the count dictionary.
		"""
		return self._markers_count[key]
