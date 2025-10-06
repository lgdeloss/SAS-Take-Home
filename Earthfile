VERSION 0.6
FROM python:3.9-slim-buster
WORKDIR /app

# Target to install dependencies and run pytest
test:
    COPY requirements.txt .
    RUN pip install -r requirements.txt
    COPY . . # Copy your project files, including test files
    RUN pytest tests/

lint: 
    RUN pip install flake8
    RUN flake8 .

format-check:
    RUN pip install black
    RUN black --check .

# Full CI pipeline
ci:
    BUILD +lint
    BUILD +format-check
    BUILD +test
