FROM python:3.11-slim

# ติดตั้ง cron
RUN apt-get update && apt-get install -y cron && rm -rf /var/lib/apt/lists/*

# สร้าง working directory
WORKDIR /app

# คัดลอกไฟล์ requirements และติดตั้ง dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# คัดลอกโค้ดทั้งหมด
COPY . .

# สร้างไฟล์ log directory
RUN mkdir -p /var/log/ingest

# สร้างไฟล์ cron job (รันทุก 3 ชั่วโมง)
RUN echo "0 */3 * * * cd /app && /usr/local/bin/python /app/rain.py >> /var/log/ingest/cron.log 2>&1" > /etc/cron.d/ingest-cron

# ให้สิทธิ์ไฟล์ cron
RUN chmod 0644 /etc/cron.d/ingest-cron

# นำ cron job เข้าสู่ระบบ
RUN crontab /etc/cron.d/ingest-cron

# สร้าง entrypoint script
RUN echo '#!/bin/bash\n\
echo "Starting cron service..."\n\
cron\n\
echo "Cron started. Running initial ingest..."\n\
python /app/rain.py\n\
echo "Initial ingest completed. Logs will be written to /var/log/ingest/cron.log"\n\
tail -f /var/log/ingest/cron.log\n\
' > /entrypoint.sh && chmod +x /entrypoint.sh

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "9000"]