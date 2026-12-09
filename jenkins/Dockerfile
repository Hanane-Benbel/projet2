# l'image officielle plus Docker CLI, Python 3 et curl.
# Sans eux, Jenkins ne pourrait ni lancer les tests ni utiliser Docker.
FROM jenkins/jenkins:lts-jdk17
USER root
RUN apt-get update && \
    apt-get install -y docker.io python3 python3-venv python3-pip curl && \
    rm -rf /var/lib/apt/lists/*
# Root pour pouvoir utiliser /var/run/docker.sock (OK pour un projet pedagogique)
USER root
