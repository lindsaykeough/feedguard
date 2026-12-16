import os
import pytest
from feedguard.network.namespaces import (create_namespaces, delete_namespaces, list_namespaces)

pytestmark = pytest.mark.skipif(os.geteuid() != 0, reason="Network namespaces operations require root privileges")

@pytest.mark.parametrize("name", ["fg-exchange", "fg-trading"])
def test_namespace_lifecyle(name):
	"""Verify namespace creation, listing and deletion."""
	if name in list_namespaces():
		pytest.skip(f"Namespace {name} already exists")

	create_namespaces(name)
	
	try:
		assert name in list_namespaces()
	finally:
		delete_namespaces(name)

	assert name not in list_namespaces()
