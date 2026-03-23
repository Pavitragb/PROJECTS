import time
from plyer import notification

def get_time(msg):
    return int(input(msg)) * 60

def notify(title, msg):
    notification.notify(title=title, message=msg, timeout=5)

print("💡 Health Reminder Started (Ctrl+C to stop)")

water = get_time("Water interval (minutes): ")
eye = get_time("Eye rest interval (minutes): ")
stretch = get_time("Stretch interval (minutes): ")

last = [time.time(), time.time(), time.time()]

try:
    while True:
        now = time.time()

        if now - last[0] >= water:
            notify("💧 Drink Water", "Time to drink water!")
            last[0] = now

        if now - last[1] >= eye:
            notify("👀 Eye Break", "Rest your eyes!")
            last[1] = now

        if now - last[2] >= stretch:
            notify("🧘 Stretch", "Stand and stretch!")
            last[2] = now

        time.sleep(5)

except KeyboardInterrupt:
    print("\nStopped.")