FROM python:3.10-slim

# تثبيت ffmpeg والاعتمادات الأساسية
RUN apt-get update && apt-get install -y \
    ffmpeg \
    git \
    python3-dev \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# نسخ الملفات
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# تشغيل البوت
CMD ["python", "main.py"]
