FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt requirements.txt
RUN pip install -r requirements.txt
COPY . .
VOLUME /data
EXPOSE 5000
CMD ["python", "app.py"]
