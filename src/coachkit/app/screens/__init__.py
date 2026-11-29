"""One module per page. Each exposes a FastAPI `router`; web.py includes them all.
Screens read through coachkit.records and render templates. They never write a record
and never call a model."""
