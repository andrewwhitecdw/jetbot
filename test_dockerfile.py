import pathlib
import re


def test_dockerfile_uses_apt_get():
    text = pathlib.Path("docker/base/Dockerfile").read_text()
    matches = re.findall(r"RUN\s+apt\s+(?:install|update|remove|purge)", text)
    assert not matches, f"Dockerfile must use apt-get, found bare apt: {matches}"
