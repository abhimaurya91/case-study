
import random
import time

min_temp = float(input("Enter minimum temperature limit: "))
max_temp = float(input("Enter maximum temperature limit: "))

print("\nTemperature Monitoring System Started...\n")

try:
    while True:
        current_temp = round(random.uniform(-10, 60), 2)
        print(f"Current Temperature: {current_temp}°C")

        if current_temp < min_temp:
            print("⚠ ALERT: Temperature is BELOW minimum limit!\n")
        elif current_temp > max_temp:
            print("⚠ ALERT: Temperature is ABOVE maximum limit!\n")
        else:
            print("✅ Temperature is within the safe range.\n")

        time.sleep(2)

except KeyboardInterrupt:
    print("\nMonitoring Stopped.")
