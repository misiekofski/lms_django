# LMS Backend

## Environment Variables

- `DJANGO_SECRET_KEY`
- `STRIPE_API_KEY`
- `STRIPE_WEBHOOK_SECRET`
- `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`
- `REDIS_URL`
- `CORS_ALLOWED_ORIGINS`

## Deployment

1. Build and run with Docker Compose:
   ```
   docker-compose up --build
   ```
2. Run migrations:
   ```
   docker-compose exec web python manage.py migrate
   ```
3. Create superuser:
   ```
   docker-compose exec web python manage.py createsuperuser
   ```

## API Endpoints

- `/api/auth/register/`
- `/api/auth/token/`
- `/api/auth/token/refresh/`
- `/api/courses/`
- `/api/courses/{id}/`
- `/api/courses/{id}/lessons/`
- `/api/courses/{id}/purchase/`
- `/api/enrollments/`
- `/api/payments/webhook/`

## Stripe

- Set `STRIPE_API_KEY` and `STRIPE_WEBHOOK_SECRET` in `.env`
- Webhook endpoint: `/api/payments/webhook/`

## Testing

- Run tests:
  ```
  docker-compose exec web python manage.py test
  ```
