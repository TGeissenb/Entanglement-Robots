#!/usr/bin/python3
# Created by Silencer @ Stackoverflow
# 2018.01.23 14:41:42 CST
# 2018.01.23 18:17:42 CST
import cv2
import numpy as np
import time
import matplotlib.pyplot as plt

path = r"C:\Users\tobia\Downloads\Entangle.png"

lower_color_bounds = np.array((0, 0, 0), dtype=np.uint8, ndmin=1)
upper_color_bounds = np.array((150, 150, 150), dtype=np.uint8, ndmin=1)

img = cv2.imread(path)

## Convert to gray, and threshold
mask = cv2.inRange(img, lower_color_bounds, upper_color_bounds)
mask = cv2.bitwise_not(mask)
mask_rgb = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
frame = img & mask_rgb

# get (i, j) positions of all RGB pixels that are black (i.e. [0, 0, 0])
black_pixels = np.where(
    (frame[:, :, 0] == 0) &
    (frame[:, :, 1] == 0) &
    (frame[:, :, 2] == 0)
)

# set those pixels to white
frame[black_pixels] = [255, 255, 255]

cv2.imwrite(path[:-4] + "_white.png", frame)
