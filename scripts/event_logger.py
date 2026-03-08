import json
import time
from datetime import datetime

def generate_event():
    return {
        "timestamp": datetime.now().isoformat(),
        "sensor_id": 1,
        "temperature": 20 + 5* (time.time() % 10) / 10,  # Simulated temperature
    }

with open("data/events.log", "a") as f:
    for _ in range(10):  # Generate 10 events
        event = generate_event()
        f.write(json.dumps(event) + "\n")