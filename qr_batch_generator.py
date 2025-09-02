import qrcode
import pandas as pd
import os

input_file = "input_data.csv"
output_folder = "generated_qrcodes"
os.makedirs(output_folder, exist_ok=True)

df = pd.read_csv(input_file)

for index, row in df.iterrows():
    data = row['data']
    filename = row['filename']
    qr = qrcode.make(data)
    qr.save(os.path.join(output_folder, f"{filename}.png"))

print("✅ Batch QR generation complete.")
