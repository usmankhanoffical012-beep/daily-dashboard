import asyncio

import httpx
from flask import Flask, render_template_string, request
from pydantic import ValidationError

from daily_dashboard import load_cards

app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Daily Dashboard</title>
  <style>
    body { font-family: system-ui, sans-serif; background: #f4f6f8; color: #1d2733;
           margin: 0; padding: 24px 16px; }
    main { max-width: 560px; margin: 0 auto; }
    h1 { margin: 0 0 4px; }
    .sub { color: #5b6b7a; margin: 0 0 20px; }
    form { display: flex; gap: 8px; margin-bottom: 20px; }
    input { flex: 1; padding: 10px; font-size: 16px; border: 1px solid #b8c2cc;
            border-radius: 8px; }
    button { padding: 10px 18px; font-size: 16px; border: 0; border-radius: 8px;
             background: #1f6feb; color: white; cursor: pointer; }
    .card { background: white; border-radius: 12px; padding: 16px; margin-bottom: 14px;
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1); }
    .card h2 { margin: 0 0 8px; font-size: 18px; }
    .card p { margin: 0; white-space: pre-line; line-height: 1.5; }
    .message { background: #fff3cd; border-radius: 8px; padding: 12px; }
  </style>
</head>
<body>
  <main>
    <h1>Daily Dashboard</h1>
    <p class="sub">Dollar rate, weather and Islamic date for any Pakistani city</p>
    <form method="get">
      <input name="city" value="{{ city_name }}" placeholder="Enter a Pakistani city (for example Karachi)" autofocus>
      <button type="submit">Show</button>
    </form>
    {% if message %}
      <p class="message">{{ message }}</p>
    {% endif %}
    {% for card in cards %}
      <section class="card">
        <h2>{{ card.title }}</h2>
        <p>{{ card.get_text() }}</p>
      </section>
    {% endfor %}
  </main>
</body>
</html>
"""


@app.route("/")
def home():
    city_name = request.args.get("city", "").strip()
    cards = []
    message = None

    if city_name:
        try:
            result = asyncio.run(load_cards(city_name))
        except httpx.HTTPError:
            message = "Could not look up the city. Please check your internet connection and try again."
        except ValidationError:
            message = "The city service sent data in an unexpected format. Please try again later."
        else:
            if result is None:
                message = f"Could not find '{city_name}' in Pakistan. Please check the spelling."
            else:
                city, cards = result

    return render_template_string(
        PAGE, city_name=city_name, cards=cards, message=message
    )


if __name__ == "__main__":
    app.run()