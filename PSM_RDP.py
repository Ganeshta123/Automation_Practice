import cv2
import numpy as np
import pyautogui
import time
import os
import glob
from mss import mss


# -----------------------------------------
# 1. Find the latest RDP file from Downloads
# -----------------------------------------
def get_latest_rdp():
    downloads = os.path.join(os.path.expanduser("~"), "Downloads")
    rdp_files = glob.glob(os.path.join(downloads, "*.rdp"))

    if not rdp_files:
        raise FileNotFoundError("No .RDP files found in Downloads.")

    latest = max(rdp_files, key=os.path.getctime)
    print("Latest RDP:", latest)
    return latest


# -----------------------------------------
# 2. Open the RDP file
# -----------------------------------------
def open_rdp():
    file = get_latest_rdp()
    print("Opening:", file)
    os.startfile(file)
    time.sleep(3)    # Wait for popup to appear


# -----------------------------------------
# 3. OpenCV template matching to find Connect button
# -----------------------------------------
def find_and_click_connect(template_path="connect_btn.png", threshold=0.8):

    print("Loading template:", template_path)
    template = cv2.imread(template_path, cv2.IMREAD_GRAYSCALE)
    w, h = template.shape[::-1]

    sct = mss()
    monitor = sct.monitors[1]   # primary monitor

    print("Searching for Connect button...")

    for attempt in range(40):   # try for ~20 seconds
        # Capture screen
        screenshot = np.array(sct.grab(monitor))
        gray = cv2.cvtColor(screenshot, cv2.COLOR_BGR2GRAY)

        # Template match
        result = cv2.matchTemplate(gray, template, cv2.TM_CCOEFF_NORMED)
