import time
import random
import csv
from datetime import datetime

stations = ['sta1', 'sta2']

print("Starting AI Self-Healing RSSI Monitoring...\n")

# Create CSV log file
with open('network_log.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['Timestamp', 'Station', 'RSSI', 'Status'])

while True:

    with open('network_log.csv', 'a', newline='') as file:
        writer = csv.writer(file)

        for sta in stations:

            rssi = random.randint(-90, -30)

            status = "GOOD"

            if rssi < -75:
                status = "WEAK SIGNAL"

            print(f"{sta} RSSI: {rssi} dBm --> {status}")

            writer.writerow([
                datetime.now(),
                sta,
                rssi,
                status
            ])

    print("-" * 50)

    time.sleep(5)