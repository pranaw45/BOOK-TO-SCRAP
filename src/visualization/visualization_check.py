
from pathlib import Path

project_path = Path(__file__).resolve().parents[2]
output_path = project_path / "visualizations"
print("VISUALIZATION VALIDATION")

required_files=[
    "price_distribution.png",
    "rating_distribution.png",
    "category_distribution.png",
    "average_price_by_category.png",
    "stock_distribution.png",
    "average_rating_by_category.png"
]

print("\nChecking visualization files:")

for file in required_files:
    file_path= output_path / file
    if file_path.exists():
        print(file, "-Generated Successfully")
    else:
        print(file, "-Missing")

print("\nTOTAL EXPECTED CHARTS:", len(required_files))
generated_files=0

for file in required_files:
    if(output_path / file).exists():
        generated_files=generated_files+1

print("TOTAL GENARATED CHERTS:", generated_files)
print("\nVISUALIZATION VALIDATION COMPLETED!")