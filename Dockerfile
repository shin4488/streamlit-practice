FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim

# Reset the entrypoint to allow VS Code to start the container
ENTRYPOINT []
# Set working directory
WORKDIR /app

# Enable bytecode compilation
ENV UV_COMPILE_BYTECODE=1

# Install system dependencies required for VS Code Server and general development
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    curl \
    procps \
    && rm -rf /var/lib/apt/lists/*

# Copy project configuration files first for better caching
COPY pyproject.toml .
# If you had a lockfile, you would copy it here:
# COPY uv.lock .

# Install dependencies
# If we had a lockfile, we would use `uv sync --frozen --no-dev`
# Since we only have pyproject.toml for now, we rely on generating the environment
RUN uv sync --no-dev

# Copy the rest of the application
COPY . .

# Expose Streamlit port
EXPOSE 8501

# Run the application
# We use `uv run` to execute in the virtual environment created by `uv sync`
CMD ["streamlit", "run", "app.py", "--server.port", "8501"]
