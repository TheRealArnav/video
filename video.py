import cv2
from PIL import Image
import os

os.chdir("C:/Open CV/videoimg's")

folder = "C:/Open CV/videoimg's"

width = 0
height = 0

images = []

for i in os.listdir():
    if i.endswith(".png"):
        images.append(i)

for i in images:
    image = Image.open(os.path.join(folder,i))
    w,h = image.size
    width = width + w
    height = height + h

width = width//len(images)
height = height//len(images)


for i in images:
    image = Image.open(os.path.join(folder,i))

    image = image.resize((width,height),Image.Resampling.LANCZOS)
    image.save(i,"JPEG",quality = 95)




videoname = "Video.mp4"
os.chdir(folder)
video = cv2.VideoWriter(videoname,cv2.VideoWriter_fourcc(*"mpv4"),1,(width,height))
for i in images:
    video.write(cv2.imread(i))

video.release()

