import cv2
import os

image_folder = r"C:\Users\tobia\Uni\Studium\Skripten\Master-Thesis\05 Sensors\Spined Phototransistor Worm\InstronBlobing\SensorData\Video"
video_name = 'vid.mp4'

images = [img for img in os.listdir(image_folder) if img.endswith(".png")]
frame = cv2.imread(os.path.join(image_folder, images[0]))
height, width, layers = frame.shape

video = cv2.VideoWriter(os.path.join(image_folder, video_name), cv2.VideoWriter_fourcc(*'mp4v'), 1, (width,height))

for k, image in enumerate(images):
    print("Processed image {0:d} from {1:d}".format(k, len(images)))
    """
    if k > 2300 and k < 2460:
        video.write(cv2.imread(os.path.join(image_folder, image)))
    else:
        if k % 4 == 0:
            video.write(cv2.imread(os.path.join(image_folder, image)))
    """
    video.write(cv2.imread(os.path.join(image_folder, image)))

cv2.destroyAllWindows()
video.release()
