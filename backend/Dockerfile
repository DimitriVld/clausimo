ARG PYTHON_VERSION=3.12
FROM python:${PYTHON_VERSION}-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY --from=ghcr.io/astral-sh/uv:0.13.13 /uv /bin/uv
WORKDIR /app

# Utilisateur sans droits admin, pour lancer l'app
ARG UID=10001
RUN adduser --disabled-password --gecos "" --home "/nonexistent" \
    --shell "/sbin/nologin" --no-create-home --uid "${UID}" appuser

# Dépendances d'abord (changent rarement, gardées en cache)
COPY pyproject.toml uv.lock README.md ./
RUN uv sync --locked --no-dev --no-install-project

# Code ensuite (change souvent)
COPY src ./src
RUN uv sync --locked --no-dev

ENV PATH="/app/.venv/bin:$PATH"

# On installe en root, puis on lance en simple utilisateur
USER appuser
EXPOSE 8000
CMD ["uvicorn", "clausimo.main:app", "--host", "0.0.0.0", "--port", "8000"]