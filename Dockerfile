FROM python:3.12

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

RUN python -m playwright install --with-deps chromium

COPY . .

CMD ["pytest", "-v", "--html=report.html", "--self-contained-html"]