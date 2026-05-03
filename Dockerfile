FROM python:3.9-slim

WORKDIR /app

COPY . .

RUN python -m pip install --upgrade pip
RUN python -m pip install -r requirements.txt

CMD ["python", "app.py"]