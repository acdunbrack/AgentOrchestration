from pathlib import Path

import yaml


def test_sidecars_use_read_only_filesystems_with_tmpfs_mounts():
    compose_path = Path("infra/docker-compose.yml")
    compose = yaml.safe_load(compose_path.read_text())

    sidecars = {
        name: service
        for name, service in compose["services"].items()
        if name.endswith("-sidecar")
    }

    assert sidecars, "expected at least one sidecar service in compose config"

    for name, service in sidecars.items():
        assert service.get("read_only") is True, (
            f"{name} must use a read-only root filesystem"
        )
        tmpfs = service.get("tmpfs", [])
        assert "/tmp" in tmpfs, (
            f"{name} must provide an explicit writable /tmp mount"
        )
        assert "/var/tmp" in tmpfs, (
            f"{name} must provide an explicit writable /var/tmp mount"
        )
