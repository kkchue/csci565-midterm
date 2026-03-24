FROM mcr.microsoft.com/devcontainers/python:3.12-bullseye

# Fix Codespaces build failures: base image includes Yarn APT repo but key isn't available,
# which breaks apt-get update used by devcontainer features.
RUN rm -f /etc/apt/sources.list.d/yarn.list /etc/apt/sources.list.d/yarn*.list || true
