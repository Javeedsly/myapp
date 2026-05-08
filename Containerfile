FROM python:3.12-alpine
WORKDIR /app
COPY app.py /app/app.py
RUN adduser -D -u 1000 appuser
USER appuser
EXPOSE 8080
CMD ["python3", "/app/app.py"]
