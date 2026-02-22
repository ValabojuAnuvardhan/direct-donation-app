import requests
import json
import subprocess
import time

# Ensure uvicorn is running for a moment to test
server_process = subprocess.Popen(["uvicorn", "backend.main:app", "--port", "8000"], cwd="D:/direct_donation_app")
time.sleep(3) # Wait for server to boot

print("--- Testing API & Webhook ---")

try:
    # 1. Check Root
    r = requests.get("http://127.0.0.1:8000/")
    print("Root API:", r.status_code, r.json())

    # 2. Simulate User & Campaign Creation via manual DB insert (or if endpoints existed)
    # Since we didn't expose full creation endpoints for hospitals/campaigns in MVP, we test what we have.
    
    # 3. Simulate Stripe Webhook payload
    webhook_payload = {
        "type": "payment_intent.succeeded",
        "data": {
            "object": {
                "id": "pi_mock_500.0_1_1" # Matches the mock format in create_donation
            }
        }
    }
    
    headers = {"Content-Type": "application/json"}
    r = requests.post("http://127.0.0.1:8000/api/webhooks/stripe", json=webhook_payload, headers=headers)
    print("Webhook API:", r.status_code, r.json())
    
finally:
    # Cleanup server
    server_process.terminate()
    print("Test complete.")
