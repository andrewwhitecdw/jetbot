import importlib
import subprocess
import sys

import pytest


def _remove_setup_module():
    sys.modules.pop('setup', None)


def test_setup_uses_check_call_for_build_commands(monkeypatch):
    recorded = []
    def fake_check_call(cmd, *args, **kwargs):
        recorded.append(cmd)
    monkeypatch.setattr(subprocess, 'check_call', fake_check_call)
    monkeypatch.setattr('setuptools.setup', lambda **kwargs: None)
    _remove_setup_module()
    importlib.import_module('setup')
    assert recorded == [['cmake', '.'], ['make']]


def test_setup_raises_when_build_command_fails(monkeypatch):
    def fake_check_call(cmd, *args, **kwargs):
        raise subprocess.CalledProcessError(1, cmd)
    monkeypatch.setattr(subprocess, 'check_call', fake_check_call)
    _remove_setup_module()
    with pytest.raises(subprocess.CalledProcessError):
        importlib.import_module('setup')
