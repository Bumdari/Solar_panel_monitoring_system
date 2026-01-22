import pandas as pd
import base64
from PIL import Image
from io import BytesIO
import os

def letterbox_with_top_bottom_padding(img, target_size=640, pad_color=(0, 0, 0)):
    w, h = img.size
    scale = min(target_size / w, target_size / h)
    new_w = int(w * scale)
    new_h = int(h * scale)

    resized = img.resize((new_w, new_h), Image.BILINEAR)

    new_img = Image.new("RGB", (target_size, target_size), pad_color)

    left = (target_size - new_w) // 2
    top = (target_size - new_h) // 2

    new_img.paste(resized, (left, top))
    return new_img

df = pd.read_csv("users_data5.csv")

output_dir = "raw_output_images"
os.makedirs(output_dir, exist_ok=True)

for idx, row in df.iterrows():
    img_base64 = str(row["image_src"])
    image_id = row["id"]

    if img_base64 == "nan" or len(img_base64) < 50:
        continue

    if "," in img_base64:
        img_base64 = img_base64.split(",")[1]

    try:
        img_bytes = base64.b64decode(img_base64)
        img = Image.open(BytesIO(img_bytes)).convert("RGB")

        img = letterbox_with_top_bottom_padding(img, 640, pad_color=(0, 0, 0))

        save_path = os.path.join(output_dir, f"{image_id}.jpg")
        img.save(save_path)

        print(f"Saved: {save_path}")

    except Exception as e:
        print(f"Error processing ID {image_id}: {e}")
