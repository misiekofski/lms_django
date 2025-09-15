FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt \
	&& pip install gunicorn
COPY . .
ENV DJANGO_SETTINGS_MODULE=lms_backend.settings
CMD ["gunicorn", "lms_backend.wsgi:application", "--bind", "0.0.0.0:8000"]
