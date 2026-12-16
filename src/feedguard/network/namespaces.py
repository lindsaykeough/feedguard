import subprocess
ALLOWED_NAMESPACES = frozenset({"fg-exchange", "fg-trading"})

def list_namespaces() -> list[str]:
	"""RETURNS THE NAME OF EXISTING NETWORK NAMESPACES"""
	
	results = subprocess.run(["ip", "netns", "list"], capture_output=True, text=True, check=True)
	namespaces = []
	results = results.stdout.splitlines()
	
	for fields in results:
		fields = fields.split()
		if fields:
			namespaces.append(fields[0])

	return namespaces

def create_namespaces(name: str) -> None:
	"""CREATE NAMESPACE"""
	
	_validate_namespace(name)
	subprocess.run(["ip", "netns", "add", name], capture_output=True, text=True, check=True)


def delete_namespaces(name: str) -> None:
	"""DELETE NAMESPACE"""
	
	_validate_namespace(name)	

	subprocess.run(["ip", "netns", "delete", name], capture_output=True, text=True, check=True)

def _validate_namespace(name: str) -> None:
	"""Validate a namespace name."""
	if name not in ALLOWED_NAMESPACES:
		raise ValueError(f"Unsupported namespace name: {name!r}")

