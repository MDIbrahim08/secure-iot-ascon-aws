# Secure IoT Communication using ASCON and AWS IoT Core

This project demonstrates secure communication for Internet of Things (IoT) devices using the **ASCON lightweight cryptographic algorithm** and **AWS cloud services**.  

The system encrypts sensor data on an IoT device, sends the encrypted packet to **AWS IoT Core using MQTT**, and decrypts the data in the cloud using **AWS Lambda**.

---

## Project Architecture

IoT Device (Python Script)  
↓  
ASCON Encryption  
↓  
AWS IoT Core (MQTT Broker)  
↓  
AWS Lambda  
↓  
ASCON Decryption  
↓  
Recovered Sensor Data

---

## Features

- Performance comparison between **AES-128-GCM and ASCON-128**
- Lightweight encryption for IoT data
- Secure MQTT communication with AWS IoT Core
- Cloud-based decryption using AWS Lambda
- Demonstrates secure end-to-end IoT data pipeline

---

## Technologies Used

- Python
- ASCON Cryptography
- AWS IoT Core
- AWS Lambda
- MQTT Protocol
- Git & GitHub

---

## Project Files

| File | Description |
|-----|-------------|
| `aes_vs_ascon.py` | Benchmark script comparing AES and ASCON encryption performance |
| `device_mqtt.py` | Encrypts sensor data using ASCON and publishes to AWS IoT Core |
| `lambda_decrypt.py` | AWS Lambda function that decrypts ASCON encrypted messages |
| `lambda_package/` | Packaged dependencies required for Lambda deployment |

---

## Example Workflow

1. IoT device generates sensor data (Temperature:28C).
2. Data is encrypted using the **ASCON encryption algorithm**.
3. Encrypted data is transmitted to **AWS IoT Core** via MQTT.
4. **AWS Lambda** receives and decrypts the encrypted message.
5. The original sensor data is recovered in the cloud.

---

## Security Note

AWS IoT certificates and private keys are **not included in this repository** for security reasons.

These credentials are generated in **AWS IoT Core during device setup**.

---

## Author

**Mohammed Ibrahim**  
BCA – Data Science  
Chanakya University

---

## License

This repository is created for **educational purposes** as part of the *Cloud and IoT Security* coursework.