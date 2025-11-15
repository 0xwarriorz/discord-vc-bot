FROM python:3.10-slim

# تثبيت الحاجات اللي discord.py بيحتاجها عشان الصوت يشتغل
RUN apt-get update && \
    apt-get install -y --no-install-recommends gcc libopus-dev ffmpeg build-essential && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt /app
RUN pip install --no-cache-dir -r requirements.txt

COPY . /app

CMD ["python", "main.py"]
