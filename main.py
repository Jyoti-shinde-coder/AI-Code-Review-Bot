from fastapi import FastAPI, Request
import json

app = FastAPI()

@app.post("/webhook")
async def webhook_listener(request: Request):
    payload = await request.json()
    print(" Webhook received:")
    print(json.dumps(payload, indent=2))

    action = payload.get("action")
    if action == "opened":
        pr = payload["pull_request"]
        print(f"New Pull Request: {pr['title']} by {pr['user']['login']}")
    return {"status": "ok"}
