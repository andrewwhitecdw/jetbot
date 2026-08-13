import pathlib


def test_docker_models_build_script_is_hardened():
    script = pathlib.Path("docker/models/build.sh").read_text()
    assert "#!/bin/bash\n" in script
    assert "set -euo pipefail\n" in script
    assert (
        'BASE_IMAGE="${JETBOT_DOCKER_REMOTE}/jetbot:base-${JETBOT_VERSION}-${L4T_VERSION}"'
        in script
    )
    assert (
        '-t "${JETBOT_DOCKER_REMOTE}/jetbot:models-${JETBOT_VERSION}-${L4T_VERSION}"'
