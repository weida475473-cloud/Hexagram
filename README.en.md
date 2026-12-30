# I Ching Automatic Divination System

[繁體中文](README.md) | [English](README.en.md)

An automatic I Ching divination system built with C and Python.

## Introduction

This project combines the traditional I Ching divination process with modern programming technologies to provide a simple and accessible web-based divination system.

## Technology Stack

| Technology | Purpose |
|---|---|
| C | Core divination logic and calculations |
| Python 3 | HTTP server, program execution, and data processing |
| GCC | C compiler |
| HTML | Web user interface |
| Docker | Application containerization and deployment |

## Project Structure

```text
Hexagram/
├── hexagram.c          # Core divination logic written in C
├── hexagram_gui.py     # Python HTTP server
├── hexagram.html       # Web user interface
├── Dockerfile          # Docker build configuration
├── render.yaml         # Render deployment configuration
├── .gitignore          # Git ignore rules
└── README.md           # Project documentation
```

## Local Setup

### Requirements

- Python 3
- GCC
- Linux or another system with a compatible compilation environment

### 1. Clone the Repository

```bash
git clone https://github.com/weida475473-cloud/Hexagram.git
cd Hexagram
```

### 2. Run the Application

```bash
python3 hexagram_gui.py
```

The application automatically invokes GCC to compile `hexagram.c`, then starts the Python HTTP server.

Default local address:

```text
http://127.0.0.1:8765
```

To change the listening address or port:

```bash
HOST=0.0.0.0 PORT=8765 python3 hexagram_gui.py
```

## API

### POST `/divine`

Sends a divination request to the backend.

```http
POST /divine
```

The backend executes the compiled C program, parses its output, and returns the result in JSON format.

## Docker Deployment

The project includes a Dockerfile for building an environment containing Python and GCC.

### Build the Image

```bash
docker build -t hexagram .
```

### Run the Container

```bash
docker run --rm -p 8765:10000 -e PORT=10000 hexagram
```

Access the application at:

```text
http://127.0.0.1:8765
```

## License

No open-source license has been specified yet.
