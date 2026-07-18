import time 
from plyer import notification
while True:
    print("Plzz sip Some Water")
    notification.notify(title="Plzz drink some water ",
                        message = "You need to drink some water")
    time.sleep(60*60)

