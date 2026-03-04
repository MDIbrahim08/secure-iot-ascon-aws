# Name: Mohammed Ibrahim
# Course: Cloud & IoT Security
# Assignment 1 - AES-128-GCM vs ASCON-128 Performance Comparison

import time
import platform
import ascon
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

# Display System Info (Important for academic credibility)
print("System Information:")
print("OS:", platform.system(), platform.release())
print("Processor:", platform.processor())
print("Python Version:", platform.python_version())
print("-" * 50)

# Setup Data
data = b"temp:24.5;unit:C;sensor_id:001"
key = get_random_bytes(16)
nonce = get_random_bytes(16)
ad = b"header_info"

iterations = 50000
print(f"Testing performance for {iterations} iterations...\n")

# --- ASCON Test ---
start_ascon = time.time()
for _ in range(iterations):
    ct_ascon = ascon.encrypt(key, nonce, ad, data)
end_ascon = time.time()
ascon_time = end_ascon - start_ascon

# --- AES-GCM Test ---
start_aes = time.time()
for _ in range(iterations):
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce[:12])
    cipher.update(ad)
    ct_aes, tag = cipher.encrypt_and_digest(data)
end_aes = time.time()
aes_time = end_aes - start_aes

print("Results:")
print(f"ASCON-128 Time: {ascon_time:.4f} seconds")
print(f"AES-128-GCM Time: {aes_time:.4f} seconds")

if aes_time > 0:
    efficiency = ((aes_time - ascon_time) / aes_time) * 100
    print(f"Efficiency Difference: {efficiency:.2f}%")

print("-" * 50)
print("Benchmark Completed Successfully")
