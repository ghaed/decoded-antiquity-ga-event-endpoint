import os
import requests
from flask import Flask, request, Response

MEASUREMENT_ID = os.environ["GA4_MEASUREMENT_ID"]
API_SECRET = os.environ["GA4_API_SECRET"]

GA4_ENDPOINT = (
    f"https://www.google-analytics.com/mp/collect"
    f"?measurement_id={MEASUREMENT_ID}&api_secret={API_SECRET}"
)

PIXEL_BYTES = (
    b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01"
    b"\x08\x06\x00\x00\x00\x1f\x15\xc4\x89\x00\x00\x00\x0cIDATx\x9cc`\x00"
    b"\x00\x00\x02\x00\x01\xe2!\xbc3\x00\x00\x00\x00IEND\xaeB`\x82"
)

app = Flask(__name__)

@app.route("/snap-pixel")
def snap_pixel():
    ad_id = request.args.get("ad_id")
    campaign_id = request.args.get("campaign_id")

    payload = {
        "client_id": "snap_dogfood.1234567890",  # or generate per-user-ish if you want
        "events": [
            {
                "name": "snap_impression",
                "params": {
                    "ad_id": ad_id,
                    "campaign_id": campaign_id,
                    "engagement_time_msec": "1",
                },
            }
        ],
    }

    try:
        requests.post(GA4_ENDPOINT, json=payload, timeout=2)
    except Exception:
        # For dogfood, you can ignore or log somewhere
        pass

    return Response(
        PIXEL_BYTES,
        mimetype="image/png",
        headers={"Cache-Control": "no-store"},
    )

