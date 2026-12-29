import time
import keyboard

input()

start = time.time()

input ()

end = time.time()

elapsed = end - start

minutes = int(elapsed // 60)
seconds = int(elapsed % 60)
mili = int((elapsed * 1000) % 1000)

print(f"{minutes:02}:{seconds:02}.{mili:03}")
