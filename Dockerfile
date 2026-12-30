FROM python:3.12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc libc6-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY hexagram.c hexagram.html hexagram_gui.py ./

ENV HOST=0.0.0.0
EXPOSE 10000

CMD ["python3", "hexagram_gui.py"]
