from roboflow import Roboflow
rf = Roboflow(api_key="A7VnNbqJy8TBYVt20z4I")
project = rf.workspace("ezbot").project("2025")
version = project.version(6)
dataset = version.download("yolov11")
