import time
import random
import paho.mqtt.client as mqtt

BROKER = "mqtt"
TOPIC = "sensor/data"

def on_connect(client, userdata, flags, rc):
    print("✅ Sensor connected to broker", flush=True)

client = mqtt.Client()
client.on_connect = on_connect

client.connect(BROKER, 1883, 60)
client.loop_start()

print("🚀 Sensor started...", flush=True)

while True:
    temperature = random.randint(20, 40)
    message = f"Temperature: {temperature}"

    client.publish(TOPIC, message)
    print("📤 Sent:", message, flush=True)

    time.sleep(2)