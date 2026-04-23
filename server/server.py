import paho.mqtt.client as mqtt

BROKER = "mqtt"
TOPIC = "sensor/data"

def on_connect(client, userdata, flags, rc):
    print("✅ Server connected to broker", flush=True)
    client.subscribe(TOPIC)

def on_message(client, userdata, msg):
    print("📥 Received:", msg.payload.decode(), flush=True)

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, 1883, 60)

print("🚀 Server started...", flush=True)

client.loop_forever()