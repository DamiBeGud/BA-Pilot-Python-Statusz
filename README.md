# Parcel Packing readiness pilot

This source-only FastAPI pilot returns a packing plan for a bounded number of items. It uses no external services or credentials.

Install with `python -m pip install -r requirements.txt`, run tests with `python -m pytest`, and start with `uvicorn parcel_packing.app:app --host 0.0.0.0 --port 8231`.

`GET /statusz` is the readiness endpoint and returns `{"status":"ready"}`. `POST /pack` accepts integer `items` from 0 to 1000 and `box_capacity` from 1 to 100. Sending `{"items":17,"box_capacity":6}` returns `{"full_boxes":2,"remainder":5,"total_boxes":3}`. A zero box capacity returns HTTP 422.
