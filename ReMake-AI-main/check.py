import sys
from PIL import Image, ImageOps

from src import predict

image = ImageOps.exif_transpose(Image.open(sys.argv[1])).convert("RGB")
result = predict.analyze(image)

print("\nYOUR MODEL:")
for name, score in result["all_predictions"].items():
    print(f"  {name}: {score:.1%}")

print("\nCLIP:", predict.clip_material(image))
print("FINAL:", result["material"], f"{result['confidence']:.1%}")