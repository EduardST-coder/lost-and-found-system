FROM mcr.microsoft.com/devcontainers/python:1-3.12-bookworm

USER root

# Видаляємо застарілий Yarn APT-репозиторій,
# який блокує встановлення Docker-in-Docker.
RUN set -eu; \
    if [ -f /etc/apt/sources.list ]; then \
        sed -i '\|dl.yarnpkg.com/debian|d' /etc/apt/sources.list; \
    fi; \
    find /etc/apt/sources.list.d -type f \
        \( -name '*.list' -o -name '*.sources' \) \
        -exec grep -l 'dl.yarnpkg.com/debian' {} \; -delete

USER vscode
