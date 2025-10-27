# Use Go 1.25 (supports mcp-go)
FROM golang:1.25-alpine

WORKDIR /app

# Copy go.mod and go.sum *first* to leverage Docker layer caching
# This is a best practice for Go builds
COPY go.mod go.sum ./

# Install dependencies before copying the rest of the source code
# This will use the go.mod/go.sum that was just copied
RUN go mod download

# Copy all the rest of the source code
COPY . .

# Build the binary
RUN go build -o main .

# Expose MCP server port
EXPOSE 8080

# Run the binary
CMD ["./main"]
