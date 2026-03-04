# Name: Mohammed Ibrahim
# Assignment 2 - Lambda Decryption

import json
import ascon

key = b'1234567890123456'
nonce = b'1234567890123456'
ad = b"header"

def lambda_handler(event, context):

    encrypted_hex = event['encrypted_data']
    ciphertext = bytes.fromhex(encrypted_hex)

    decrypted = ascon.decrypt(key, nonce, ad, ciphertext)

    print("Decrypted Data:", decrypted.decode())

    return {
        "statusCode": 200,
        "body": decrypted.decode()
    }