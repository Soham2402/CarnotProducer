import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883
TOPIC = "carnot/location"


## Only used for testing
def on_message(client, userdata, msg):
    print(f"Received from {msg.topic}: {msg.payload.decode()}")


client = mqtt.Client(client_id="backend-listener")
client.connect(BROKER, PORT)
client.subscribe(TOPIC)
client.on_message = on_message

print("Listening for messages...")
client.loop_forever()
