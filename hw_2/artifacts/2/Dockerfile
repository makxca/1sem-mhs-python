FROM python:3.11-slim

RUN apt-get update && apt-get install -y \
    texlive-latex-base \
    texlive-latex-extra \
    curl \
    && rm -rf /var/lib/apt/lists/*

RUN curl -LsSf https://astral.sh/uv/install.sh | sh
ENV PATH="/root/.cargo/bin:${PATH}"

WORKDIR /app

COPY ../../pyproject.toml ./
COPY ../../src/ ./src/
COPY . ./artifacts/2/

RUN mkdir -p artifacts/2

RUN uv sync

CMD ["sh", "artifacts/2/script.sh"]
