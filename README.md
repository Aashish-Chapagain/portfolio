# Django Portfolio

Brutalist multi-page portfolio built with Django.

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```
pip install -r requirements.txt
```

3. Run migrations and start the server:

```
python manage.py migrate
python manage.py runserver
```

Visit http://127.0.0.1:8000

## Email setup (Gmail SMTP)

1. Copy `.env.example` to `.env` and fill in your values.
2. For Gmail, create an App Password and use it as `EMAIL_HOST_PASSWORD`.
3. Set `CONTACT_DESTINATION_EMAIL` to the inbox that should receive contact form messages.

If you want to test without sending real emails, you can set:

```
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

## Customize

- Update profile data in portfolio_app/views.py.
- Edit templates in portfolio_app/templates/portfolio_app.
- Adjust styles in portfolio_app/static/portfolio_app/css/style.css.

## Deploy on Render (Postgres)

1. Push this repo to GitHub.
2. Create a new Render Web Service and connect the repo.
3. Render will read render.yaml and provision Postgres automatically.
4. Update these env vars in Render after the first deploy:

```
DJANGO_CSRF_TRUSTED_ORIGINS=https://YOUR-RENDER-SERVICE.onrender.com
DJANGO_ALLOWED_HOSTS=.onrender.com
EMAIL_HOST_USER=youraddress@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=Aashish Chapagain <youraddress@gmail.com>
CONTACT_DESTINATION_EMAIL=chapagainaashish07@gmail.com
```

5. Add your custom domain in Render and update:

```
DJANGO_ALLOWED_HOSTS=.onrender.com,yourdomain.com.np
DJANGO_CSRF_TRUSTED_ORIGINS=https://YOUR-RENDER-SERVICE.onrender.com,https://yourdomain.com.np
```

## DNS + SSL for .com.np

1. In Render, add your custom domain (e.g., `yourdomain.com.np` and `www.yourdomain.com.np`).
2. In your domain DNS:

```
Type: CNAME
Name: www
Value: YOUR-RENDER-SERVICE.onrender.com
```

3. For the apex/root domain (`yourdomain.com.np`), use the record type supported by your DNS provider:
	- If it supports ALIAS/ANAME, point it to `YOUR-RENDER-SERVICE.onrender.com`.
	- If it only supports A records, follow the exact IPs shown in Render's domain setup page.
4. Wait for DNS to propagate, then Render will issue SSL automatically.
