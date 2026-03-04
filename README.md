\# Secure IoT Communication using ASCON and AWS



This project demonstrates secure IoT communication using the ASCON lightweight encryption algorithm and AWS IoT Core.



\## Architecture



IoT Device (Python)

&nbsp;       ↓

ASCON Encryption

&nbsp;       ↓

AWS IoT Core (MQTT)

&nbsp;       ↓

AWS Lambda

&nbsp;       ↓

ASCON Decryption



\## Files



aes\_vs\_ascon.py

\- Benchmark comparison between AES-128-GCM and ASCON encryption.



device\_mqtt.py

\- Encrypts IoT sensor data using ASCON and sends it to AWS IoT Core using MQTT.



lambda\_decrypt.py

\- AWS Lambda function that decrypts the encrypted packet in the cloud.



\## Technologies Used



Python  

ASCON cryptography  

AWS IoT Core  

AWS Lambda  

MQTT protocol

