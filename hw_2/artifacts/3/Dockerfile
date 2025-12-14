FROM python:3.11-slim

RUN apt-get update && apt-get install -y \
    texlive-latex-base \
    texlive-latex-extra \
    curl \
    && rm -rf /var/lib/apt/lists/*

RUN curl -LsSf https://astral.sh/uv/install.sh | sh
ENV PATH="/root/.local/bin:${PATH}"

WORKDIR /app

COPY pyproject.toml ./
COPY src/ ./src/

RUN mkdir -p artifacts/2

RUN uv sync

COPY artifacts/2/script.sh ./artifacts/2/

CMD ["sh", "artifacts/2/script.sh"]
CMD ["sleep", "600"]
