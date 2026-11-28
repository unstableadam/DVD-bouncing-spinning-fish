import cv2
import pygetwindow as gw
from screeninfo import get_monitors
import random
import time
import win32gui
import win32con
import os
import sys

if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
else:
    base_path = os.path.dirname(os.path.abspath(__file__))

video = os.path.join(
    base_path,
    "funky town low quality fish.mp4"
)

monitor = next((m for m in get_monitors() if m.is_primary), get_monitors()[0])

screen_width = monitor.width
screen_height = monitor.height

speedx = 8
speedy = 8

directionx = random.choice([-speedx, speedx])
directiony = random.choice([-speedy, speedy])

cap = cv2.VideoCapture(video)

cv2.namedWindow("frame", cv2.WINDOW_NORMAL)
ret, frame = cap.read()

cv2.imshow("frame", frame)
cv2.waitKey(1)

window = gw.getWindowsWithTitle("frame")[0]

x = 0
y = 0
window.moveTo(x, y)

winHandle = win32gui.FindWindow(None, "frame")

win32gui.SetWindowPos(
    winHandle,
    win32con.HWND_TOPMOST,
    x, y,
    0, 0,
    win32con.SWP_NOSIZE | win32con.SWP_SHOWWINDOW
)

window_width = window.width
window_height = window.height

while True:
    ret, frame = cap.read()

    if not ret:
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue
    cv2.imshow("frame", frame)

    x += speedx
    y += speedy

    if x <= 0:
        x = 0
        speedx = abs(speedx)

    elif x + window_width >= screen_width:
        x = screen_width - window_width
        speedx = -abs(speedx)

    if y <= 0:
        y = 0
        speedy = abs(speedy)

    elif y + window_height >= screen_height:
        y = screen_height - window_height
        speedy = -abs(speedy)

    window.moveTo(x, y)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

    time.sleep(0.01)

cap.release()
cv2.destroyAllWindows()


