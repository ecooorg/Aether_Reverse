FROM node:22-bookworm-slim

ENV DEBIAN_FRONTEND=noninteractive \
    PIP_BREAK_SYSTEM_PACKAGES=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update \
 && apt-get install -y --no-install-recommends python3 python-is-python3 python3-pip git ca-certificates \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /opt/aether
COPY package.json package-lock.json ./
RUN npm ci --ignore-scripts
COPY aether/requirements.txt /tmp/aether-requirements.txt
RUN python -m pip install --no-cache-dir -r /tmp/aether-requirements.txt

ENV PATH="/opt/aether/node_modules/.bin:${PATH}" \
    NODE_PATH="/opt/aether/node_modules" \
    HOME="/tmp/aether-home"

ENTRYPOINT ["/bin/sh", "-lc"]
