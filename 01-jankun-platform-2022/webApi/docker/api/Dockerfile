FROM python:latest

COPY src /app
WORKDIR /app
RUN ./scripts/install.sh
ENTRYPOINT ./scripts/launch.sh
