from ultralytics import YOLO
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--model', type=str, default='yolo11m', help='model name')
args = parser.parse_args()

model = YOLO(f'{args.model}.pt')

# Enable W&B logging in YOLO training
model.train(data='data.yaml', epochs=40, imgsz=640, batch=8,
            name= f"{args.model}")
