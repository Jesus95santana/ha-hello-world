#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

if [[ -e config || -L config ]]; then
    echo "Refusing to overwrite ./config. Check its contents before migrating." >&2
    exit 1
fi

volume=${1:-ha-hello-world_ha_config}
label=$(docker volume inspect --format '{{index .Labels "com.docker.compose.volume"}}' "$volume")
if [[ $label != ha_config ]]; then
    echo "Expected the old Compose ha_config volume." >&2
    exit 1
fi

image=$(docker compose -f compose.yaml config --images homeassistant)
docker compose stop --timeout 60 homeassistant
running=$(docker ps -q --filter "volume=$volume")
if [[ -n $running ]]; then
    echo "Another container is still using $volume. Stop it before migrating." >&2
    exit 1
fi

# Copy a stopped database and hidden files. Keep incomplete copies out of ./config.
mkdir -p -m 700 .ha-dev
stage=$(mktemp -d .ha-dev/migration.XXXXXXXX)
if [[ -n ${SUDO_UID:-} ]]; then
    chown "$SUDO_UID:$SUDO_GID" "$stage"
fi
docker run --rm --network none --entrypoint sh \
    -v "$volume:/old:ro" -v "$PWD/$stage:/new:Z" "$image" -ec '
        test -f /old/configuration.yaml
        owner=$(stat -c "%u:%g" /new)
        cp -a /old/. /new/
        chmod 700 /new
        chown -R "$owner" /new
    '
mv "$stage" config
echo "Copied $volume to ./config. The original volume is still available."
