from ultralytics import YOLOE

model = YOLOE("yoloe-11s-seg-pf.pt")

for result in model.predict(source=0, show=True, conf=0.3, stream=True):
    pass