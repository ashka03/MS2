import redis
import json

REDIS_HOST = "34.130.181.133"
REDIS_PORT = 6379
REDIS_PASSWORD = "sofe4630u"

r = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    password=REDIS_PASSWORD,
    decode_responses=True
)

print("Reading stored sensor data...\n")

found = False

for key in r.scan_iter("sensor:*"):
    found = True
    value = r.get(key)
    record = json.loads(value)

    print(f"Key: {key}")
    for k, v in record.items():
        print(f"  {k}: {v}")
    print("-" * 40)

if not found:
    print("No sensor records found in Redis")

input("Press Enter to exit...")
