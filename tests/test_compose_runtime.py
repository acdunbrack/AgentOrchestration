from pathlib import Path

import yaml


def test_sidecar_compose_enforces_read_only_rootfs():
    compose_path = Path("infra/docker-compose.yml")
    data = yaml.safe_load(compose_path.read_text())

    sidecars = {
        name: config
        for name, config in data["services"].items()
        if name.endswith("-sidecar")
    }

    assert sidecars, "expected at least one sidecar service"

    for name, config in sidecars.items():
        assert config.get("read_only") is True, name
        assert config.get("tmpfs") == ["/tmp"], name
        assert any(
            "/tmp" in volume for volume in config.get("volumes", [])
        ), name
