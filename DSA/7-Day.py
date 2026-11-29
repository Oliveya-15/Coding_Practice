# Terminal Matrix Rain
import os
import random
import shutil
import time

col=shutil.get_terminal_size().columns
drop=[0]*col
char="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ@#$%&*"

GREEN = "\033[92m"
RESET = "\033[0m"

try:
    os.system("cls" if os.name == "nt" else "clear")
    while True:
        line=""
        for i in range(col):
            if drop[i]==0 and random.random() <0.02:
                drop[i]=random.randint(5,20)

            if drop[i]>0:
                line += random.choice(char)
                drop[i]-=1
            else:
                line+=" "
        print(f"{GREEN}{line}{RESET}")
        time.sleep(0.05)
except KeyboardInterrupt:
    print(f"{RESET}\nMatrix exited.")


