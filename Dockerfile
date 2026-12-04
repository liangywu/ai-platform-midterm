FROM python:3.12-slim

WORKDIR /app

# 安裝 uv 工具
RUN pip install --no-cache-dir uv

# 先複製相依清單再安裝：程式改動時這層可以命中快取
COPY pyproject.toml uv.lock README.md ./
COPY src ./src
RUN uv sync --no-dev

# 再複製程式碼
COPY . .

# 容器裡的 localhost 是容器自己，要連主機上的 Ollama 得用 host.docker.internal
ENV OLLAMA_HOST=http://host.docker.internal:11434 \
    PYTHONUNBUFFERED=1

# 以非 root 使用者執行
RUN useradd --system --no-create-home app && chown -R app /app
USER app

CMD ["uv", "run", "--no-dev", "main.py"]
