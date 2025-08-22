FROM python:3.13.5

WORKDIR /project

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

ENTRYPOINT [ "python" ]

ENV SSLVERIFY_DOMAINS="google.com"

ENV SSLVERIFY_PORT="8000"

CMD [ "main.py" ]