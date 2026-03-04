FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN apt-get update && apt-get install -y gcc default-libmysqlclient-dev pkg-config && rm -rf /var/lib/apt/lists/*
RUN pip install Flask==2.3.3 flask-cors Flask-MySQLdb Flask-SQLAlchemy requests
CMD ["python", "run.py"]
