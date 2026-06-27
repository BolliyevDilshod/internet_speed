import requests
import time
import sys

url = sys.argv[1]

times = []
total_bytes = 0

for i in range(10):
    start = time.time()
    response = requests.get(url)
    end = time.time()

    diff = end - start
    bytes_downloaded = len(response.content)

    times.append(diff)
    total_bytes += bytes_downloaded

    print(f"{i + 1}-so'rov: {diff:.2f} sekund | {bytes_downloaded} bayt")

avg_time = sum(times) / len(times)
total_mb = total_bytes / (1024 * 1024)
speed = total_mb / sum(times)

print(f"\n Natijalar:")
print(f"  O'rtacha vaqt: {avg_time:.2f} sekund")
print(f" Jami yuklangan: {total_mb:.2f} MB")
print(f" Tezlik: {speed:.2f} MB/s")