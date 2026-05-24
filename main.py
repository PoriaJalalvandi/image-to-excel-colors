from PIL import Image
import csv
from openpyxl import Workbook
from openpyxl.styles import PatternFill

wb = Workbook()
ws = wb.active
ws.title = "Colors"

image_path = "input/sample-image.png"
image = Image.open(image_path)
image_mode = image.mode
image_size = image.size
block_size = 10

csv_path = "output/image-colors.csv"
with open(csv_path, "w", newline="") as csvfile:
    csv_writer = csv.writer(csvfile)
    csv_writer.writerow(["Block X", "Block Y", "Average R", "Average G", "Average B"])

    for y in range(0, image_size[1] - block_size + 1, block_size):
        for x in range(0, image_size[0] - block_size + 1, block_size):
            block = image.crop((x, y, x + block_size, y + block_size))
            pixels = list(block.get_flattened_data())

            r_total = 0
            g_total = 0
            b_total = 0

            for r, g, b in pixels:
                r_total += r
                g_total += g
                b_total += b

            count = len(pixels)
            avg_r = r_total // count
            avg_g = g_total // count
            avg_b = b_total // count

            csv_writer.writerow([x, y, avg_r, avg_g, avg_b])  

            hex_color = f"{avg_r:02X}{avg_g:02X}{avg_b:02X}"
            cell = ws.cell(row= (y // block_size) + 1, column= (x // block_size) + 1)
            cell.fill = PatternFill(fill_type="solid", start_color="FF" + hex_color, end_color="FF" + hex_color)

wb.save("output/image-colors.xlsx")
