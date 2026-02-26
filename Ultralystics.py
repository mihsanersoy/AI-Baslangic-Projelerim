from ultralytics import YOLO

model = YOLO("yolov8s-world.pt")

model.set_classes(["mentos box", "toilet paper", "glasses", "clothing", "cup", "earphones", "keys", "lock"])

model.predict(source = 0, show = True)