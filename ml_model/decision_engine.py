import pandas as pd
import time

print("Starting AI Decision Engine...\n")

RSSI_THRESHOLD = -50

while True:

    try:
        df = pd.read_csv("../monitoring/network_log.csv")

        latest_entries = df.tail(2)

        for index, row in latest_entries.iterrows():

            station = row['Station']
            rssi = row['RSSI']

            print(f"{station} Current RSSI: {rssi} dBm")

            if rssi < RSSI_THRESHOLD:

                print(f"AI DECISION: Weak signal detected for {station}")

                print(f"SELF-HEALING ACTION: Switching {station} to Backup AP (ap2)\n")

            else:

                print(f"{station} connection stable.\n")

        print("------------------------------------------------")

        time.sleep(5)

    except Exception as e:

        print("Error:", e)

        time.sleep(5)