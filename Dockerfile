FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY mcp_server.py /app/mcp_server.py
RUN useradd --create-home --uid 10001 zerodep
USER 10001
ENTRYPOINT ["python3", "-B", "/app/mcp_server.py"]
