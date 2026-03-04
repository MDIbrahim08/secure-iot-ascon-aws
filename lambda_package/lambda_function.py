import json
import ascon

key = b"0123456789abcdef"
nonce = b"0000000000000000"
associated_data = b"iot"

def lambda_handler(event, context):

    encrypted_hex = event["encrypted_data"]

    ciphertext = bytes.fromhex(encrypted_hex)

    decrypted = ascon.decrypt(key, nonce, associated_data, ciphertext)

    print("Decrypted data:", decrypted.decode())

    return {
        "statusCode": 200,
        "body": decrypted.decode()
    }