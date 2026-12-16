import pytest
from unittest.mock import patch
from feedguard.network.namespaces import _validate_namespace, list_namespaces, create_namespaces, delete_namespaces
import subprocess



@pytest.mark.parametrize("name", ["fg-exchange","fg-trading"])
def test_validate_namespace_accepts_valid_names(name):
	_validate_namespace(name)

@pytest.mark.parametrize("name", ["fg-invalid", "default", ""])
def test_validate_namespace_rejects_invalid_names(name):
	with pytest.raises(ValueError):
		_validate_namespace(name)

@patch("feedguard.network.namespaces.subprocess.run")
def test_list_namespaces_empty(mock_run):
	mock_run.return_value.stdout = ""
	result = list_namespaces()
	assert result == []

@patch("feedguard.network.namespaces.subprocess.run")
def test_list_namespaces_multiple(mock_run):
	mock_run.return_value.stdout = "fg-exchange (id: 0)\nfg-trading (id: 1)\n"
	result = list_namespaces()
	assert result == ["fg-exchange", "fg-trading"]

@patch("feedguard.network.namespaces.subprocess.run")
def test_list_namespaces_command_failure(mock_run):
	mock_run.side_effect = subprocess.CalledProcessError(1, ["ip", "netns", "list"])
	
	with pytest.raises(subprocess.CalledProcessError):
		list_namespaces()

@pytest.mark.parametrize("name", ["fg-exchange", "fg-trading"])
@patch("feedguard.network.namespaces.subprocess.run")
def test_create_namespaces_valid(mock_run, name):
	create_namespaces(name)
	
	mock_run.assert_called_once_with(["ip", "netns", "add", name], capture_output=True, text=True, check=True)

@pytest.mark.parametrize("name", ["fg-invalid", "default", ""])
@patch("feedguard.network.namespaces.subprocess.run")
def test_create_namespaces_invalid(mock_run, name):
	with pytest.raises(ValueError):
		create_namespaces(name)
	mock_run.assert_not_called()

@pytest.mark.parametrize("name", ["fg-exchange", "fg-trading"])
@patch("feedguard.network.namespaces.subprocess.run")
def test_delete_namespaces_valid(mock_run, name):
	delete_namespaces(name)
	mock_run.assert_called_once_with(["ip", "netns", "delete", name], capture_output=True, text=True, check=True)


@pytest.mark.parametrize("name", ["fg-invalid", "default", ""])
@patch("feedguard.network.namespaces.subprocess.run")
def test_delete_namespaces_invalid(mock_run, name):
	with pytest.raises(ValueError):
		delete_namespaces(name)
	mock_run.assert_not_called()


@patch("feedguard.network.namespaces.subprocess.run")
def test_create_namespaces_command_failure(mock_run):
	mock_run.side_effect = subprocess.CalledProcessError(1, ["ip", "netns", "add", "fg-exchange"])
	with pytest.raises(subprocess.CalledProcessError):
		create_namespaces("fg-exchange")



@patch("feedguard.network.namespaces.subprocess.run")
def test_delete_namespaces_command_failure(mock_run):
	mock_run.side_effect = subprocess.CalledProcessError(1, ["ip", "netns", "delete", "fg-exchange"])
	with pytest.raises(subprocess.CalledProcessError):
		delete_namespaces("fg-exchange")
