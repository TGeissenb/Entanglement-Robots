import cv2
import matplotlib.pyplot as plt
from matplotlib.transforms import Bbox
import numpy as np
import os


key_frames = 15
start_frame = 1930
live_monitor = True
video_path = r"C:\Users\tobia\Uni\Skripten\Master-Thesis\05 Sensors\Spined Phototransistor Worm\SlowCycleResponse\20240728_CycleResponse_v9_Backup.mp4"

cap = cv2.VideoCapture(video_path)

lower_color_bounds = np.array((100, 100, 100), dtype=np.uint8, ndmin=1)
upper_color_bounds = np.array((255, 255, 255), dtype=np.uint8, ndmin=1)

frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
i = 0
background = False
fig, ax = plt.subplots(nrows=1, ncols=1, frameon=False)
print("{0:d} frames found - Starting image generation".format(frames))

while(cap.isOpened()):
    ret, orig_frame = cap.read()

    if i % key_frames != 0 or i < start_frame:
        i += 1
        continue

    if ret:
        if i == 0:
            i += 1
            continue

        if not background:
            x_nonzero, y_nonzero, _ = np.nonzero(orig_frame)
            x = [np.min(x_nonzero), np.max(x_nonzero)]
            y = [np.min(y_nonzero), np.max(y_nonzero)]

            ax.imshow(orig_frame[x[0]+1:x[1], y[0]+1:y[1], :])
            background = True

        gray = cv2.cvtColor(orig_frame, cv2.COLOR_BGR2GRAY)
        mask = cv2.inRange(orig_frame, lower_color_bounds, upper_color_bounds)
        mask_rgb = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
        frame = orig_frame & mask_rgb
        alpha = np.sum(frame, axis=-1) > 0
        alpha = np.uint8(alpha * 255)
        motion_frame = np.dstack((frame, alpha))

        ax.imshow(motion_frame[x[0]+1:x[1], y[0]+1:y[1], :])
        if live_monitor:
            cv2.imshow("Frame", motion_frame)
            cv2.imwrite(r"C:\Users\tobia\Uni\Skripten\Master-Thesis\10 Paper\Figures\Figure4 ActuatorProprioception\Frame_{0:d}_raw.png".format(i),
                        orig_frame)

    else:
        break

    i += 1
    print("Frame {0:d} of {1:d} analyzed. \t {2:.2f}% completed".format(i, frames, i/float(frames) * 100.0))
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release everything if job is finished
cap.release()
cv2.destroyAllWindows()

plt.axis("off")
plt.savefig(os.path.join(os.path.dirname(video_path), "MotionImage.png"), bbox_inches='tight', dpi=1500)
plt.show()
