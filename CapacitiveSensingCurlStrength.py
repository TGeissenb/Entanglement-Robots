import cv2
import os
import numpy as np
import time

image_path = r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Capacitive Proximity Sensor\Strength_Curl"

images_wired = []
for image in os.listdir(os.path.join(image_path, "Threaded")):
    if image.endswith(".jpg"):
        images_wired.append(os.path.join("Threaded", image))

images_notwired = []
for image in os.listdir(os.path.join(image_path, "Notthreaded")):
    if image.endswith(".jpg"):
        images_notwired.append(os.path.join("Notthreaded", image))

for image in images_wired:

    src = cv2.imread(os.path.join(image_path, image))
    imgray = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY)
    # Convert Image to Image HSV
    hsv = cv2.cvtColor(src, cv2.COLOR_BGR2HSV)

    # Defining lower and upper bound HSV values
    lower = np.array([50, 100, 100])
    upper = np.array([70, 255, 255])

    # Defining mask for detecting color
    mask = cv2.inRange(hsv, lower, upper)

    # Display Image and Mask
    cv2.imshow("Image", src)
    cv2.imshow("Mask", mask)
    """
    ret, thresh = cv2.threshold(mask, 60, 255, 0, cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU)
    contours, hierarchy = cv2.findContours(thresh, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)

    cnts = cv2.drawContours(src, contours[0], -1, (0, 255, 0), 1)

    kpCnt = len(contours[0])

    x = 0
    y = 0

    for kp in contours[0]:
        x = x + kp[0][0]
        y = y + kp[0][1]

    cv2.circle(src, (np.uint8(np.ceil(x / kpCnt)), np.uint8(np.ceil(y / kpCnt))), 1, (0, 0, 255), 3)

    cv2.namedWindow("Result", cv2.WINDOW_NORMAL)
    cv2.imshow("Result", cnts)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    """
