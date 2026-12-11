# django-restforge

Reusable helpers for Django and Django REST Framework projects, including API response helpers, viewsets, pagination, model utilities, middleware, date and time helpers, JWT helpers, and Twilio Verify helpers.

> **Early development:** The API may change between releases. Review the source and configure integrations (especially `BaseModel` and Twilio) for your project before using them in production.

## Requirements

- Python 3.9 or newer
- Django 4.2 or newer
- Django REST Framework 3.14 or newer

Install from PyPI:

```bash
python -m pip install django-restforge
```

The import package is `django_restforge`; utilities live under `django_restforge.utils`. For example:

```python
from django_restforge.utils.helper.api.custom_response import data_response, error_response
from django_restforge.utils.helper.pagination import Pagination
```

## Features

- Standardized success and error responses
- DRF viewset and pagination helpers
- Base model and object managers
- API error middleware and exception handler
- Search, filtering, date/time, email, and image helpers
- JWT token helpers
- Optional Twilio Verify helpers for SMS and email

## Configuration notes

Some helpers are project-specific and need adaptation:

- `django_restforge.utils.models.BaseModel` has a foreign key to `app_auth.UserModel`. Your project must provide that model, or you should adapt the base model before using it.
- The Twilio modules read `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, and `TWILIO_VERIFY_SERVICE_SID` from the environment via `python-decouple`. Set these values before importing those modules.
- `CurrentUserMiddleware` is provided in `django_restforge.utils.models.createupdateuser`; add it to Django's `MIDDLEWARE` if you want current-user tracking in model helpers.
- `api_exception_handler` is a DRF exception handler; configure it with `REST_FRAMEWORK["EXCEPTION_HANDLER"]` if desired. `APIErrorMiddleware` is a separate Django middleware.

## Development install

From a checkout:

```bash
python -m pip install -e .
```

## License

MIT. See [LICENSE](LICENSE).
