from google.cloud import pubsub_v1
import redis
import json
import glob
import os

# Load credentials
files = glob.glob("*.json")
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = files[0]

project_id = "milestone1-485721"
subscription_id = "labelscsv-sub"

# Redis config
REDIS_HOST = "34.130.181.133"
REDIS_PORT = 6379
REDIS_PASSWORD = "sofe4630u"

r = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    password=REDIS_PASSWORD,
    decode_responses=True
)

subscriber = pubsub_v1.SubscriberClient()
subscription_path = subscriber.subscription_path(
    project_id, subscription_id
)

print("Listening and storing messages in Redis...\n")

def callback(message):
    try:
        record = json.loads(message.data.decode("utf-8"))

        # Use time as unique key
        key = f"sensor:{record['time']}"

        r.set(key, json.dumps(record))

        print(f"Stored in Redis → {key}")

        message.ack()

    except Exception as e:
        print("Error:", e)
        message.nack()

subscriber.subscribe(subscription_path, callback=callback)

import time
while True:
    time.sleep(60)
