from ultralytics import YOLO

# To use this you need to install ultralytics using pip install ultralytics but because of large size i didn't include
# it in requirements.txt 

model = YOLO("yolo11n.pt")

for name in ["results/img.jpg", "results/final_enhanced.jpg"]:
    r = model(name, verbose=False)[0]
    print(name, len(r.boxes), r.boxes.conf.tolist(), [r.names[int(c)] for c in r.boxes.cls])
    r.save(filename=f"det_{name}")

