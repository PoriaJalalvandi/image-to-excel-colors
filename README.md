# Image to Excel Colors

Convert an image into a grid of average colors and export the result to both CSV and Excel.

This project reads an input image, splits it into fixed-size blocks, calculates the average RGB color of each block, and writes the results into a CSV file and a color-filled Excel workbook.

## Features

- Reads an image with Pillow.
- Splits the image into 10×10 pixel blocks.
- Calculates the average RGB color for each block.
- Exports block color data to CSV.
- Creates a colored Excel workbook using openpyxl.
- Produces a spreadsheet-based visual representation of the image.

## How It Works

1. The image is loaded from the `input/` folder.
2. The script processes the image block by block.
3. For each block, the average Red, Green, and Blue values are calculated.
4. The block position and average color values are written to a CSV file.
5. The RGB color is converted to a hex color code.
6. The corresponding Excel cell is filled with that color.
7. The workbook is saved as an `.xlsx` file.

## Requirements

- Python 3.x
- Pillow
- openpyxl
- csv

## Installation

Install the required packages with:

```bash
pip install pillow openpyxl
```

## Project Structure

```bash
image-to-excel-colors/
├── input/
│   └── sample-image.png
├── output/
│   ├── image-colors.csv
│   └── image-colors.xlsx
├── main.py
└── README.md
```

## Usage

1. Place your image inside the `input/` folder.
2. Update the `image_path` in `main.py` if needed.
3. Run the script:

```bash
python main.py
```

4. Check the `output/` folder for:
   - `image-colors.csv`
   - `image-colors.xlsx`

## Output Files

### CSV
The CSV file contains:
- Block X position
- Block Y position
- Average Red
- Average Green
- Average Blue

### Excel
The Excel file contains a grid of colored cells. Each cell represents one image block and is filled with the corresponding average color.

## Configuration

You can change these values in the script:

- `image_path`: path to the input image.
- `csv_path`: path to the CSV output file.
- `block_size`: size of each block in pixels.

A smaller block size gives a more detailed result. A larger block size makes the output simpler and faster to generate.

## Example

A CSV row may look like this:

```text
Block X, Block Y, Average R, Average G, Average B
0, 0, 120, 95, 80
10, 0, 118, 97, 81
```

And the Excel workbook will show the same data as colored cells.

## Author

Ali Jalalvandi  
GitHub: [poriajalalvandi](https://github.com/poriajalalvandi)  
Email: [pouriyajalalvandi@gmail.com](mailto:pouriyajalalvandi@gmail.com)
