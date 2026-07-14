from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import shutil
import os
import requests
import time
import datetime

path = r"c:\Users\maryam"
class MyHandler(FileSystemEventHandler):
    def on_modified(self, event):
        if event.is_directory:
            return event


    def move_backup(self, file):
        today_data = datetime.now().strftime("%Y-%m-%d")
        paths = os.mkdir(f"d:\oest\is:{today_data}")
        moving_file = self.on_modified(file)
        os.path.join(paths, moving_file)
        if moving_file:
            shutil.copy2(file, paths)
            print("کپی به درستی انجام شد")
            result = self.send_bale()

    def send_bale(self, message):
        TOKEN = "YOUR_TOKEN_HERE"
        CHAT_ID = "YOUR_CHAT_ID_HERE"

        url = f"https://tapi.bale.ai/bot{TOKEN}/sendMessage"
        payload = {'chat_id' : CHAT_ID, 'text': message}
        try:
            requests.post(url, json=payload, timeout=20)
            print ("به بله با موفقیت ارسال شد .")
        except Exception as e:
            print (f"خطای {e} در ارسال رخ داده")

while True:
    MyHandler.move_backup(path)

    time.sleep(1800)