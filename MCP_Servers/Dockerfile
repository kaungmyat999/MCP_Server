# Base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy requirements and install
COPY ../../../requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Correct path: Relative to the project root (the build context)
COPY MCP_Servers/Python/server.py /app/
# Expose port (adjust if needed)
EXPOSE 8081

# Run the Python MCP server
CMD ["python", "server.py"]
