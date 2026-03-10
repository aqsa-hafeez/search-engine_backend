# 1. Base image: Python 3.10 stable version
FROM python:3.10-slim

# 2. Set working directory
WORKDIR /code

# 3. System dependencies install karein (agar koi technical tool chahiye ho)
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 4. Requirements file copy karein aur packages install karein
COPY ./requirements.txt /code/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# 5. Sara project code copy karein
COPY . .

# 6. Hugging Face Spaces ke liye Port 7860 lazmi hai
# FastAPI ko 0.0.0.0 par host karna zaroori hai taake bahar se access ho sake
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "7860"]