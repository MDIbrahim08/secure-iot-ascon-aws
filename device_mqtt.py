import ssl
import json
import paho.mqtt.client as mqtt
import ascon

ENDPOINT = "azrepm9esrutz-ats.iot.us-east-1.amazonaws.com"
PORT = 8883
TOPIC = "test/topic"

ROOT_CA = "AmazonRootCA1.pem"
CERT = "device-certificate.pem.crt"
PRIVATE_KEY = "private.pem.key"

# ASCON encryption setup
key = b"0123456789abcdef"
nonce = b"0000000000000000"
associated_data = b"iot"

plaintext = b"Temperature:28C"

ciphertext = ascon.encrypt(key, nonce, associated_data, plaintext)

payload = json.dumps({
    "encrypted_data": ciphertext.hex()
})

def on_connect(client, userdata, flags, rc):
    print("Connected with result code:", rc)

client = mqtt.Client()
client.on_connect = on_connect

client.tls_set(ROOT_CA,
               certfile=CERT,
               keyfile=PRIVATE_KEY,
               tls_version=ssl.PROTOCOL_TLSv1_2)

client.connect(ENDPOINT, PORT)

client.loop_start()

client.publish(TOPIC, payload)

print("Encrypted data sent:", payload)

client.loop_stop()
client.disconnect()