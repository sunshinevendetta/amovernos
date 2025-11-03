from PIL import Image
import os

# Ruta de la imagen del grid
input_path = "grid_1024.png"  # cambia por el nombre exacto del archivo
output_folder = "output_cuts"

# Crear carpeta de salida si no existe
os.makedirs(output_folder, exist_ok=True)

# Abrir la imagen
img = Image.open(input_path)
width, height = img.size

# Confirmar tamaño esperado
if width != 1024 or height != 1024:
    raise ValueError(f"Tamaño inesperado: {width}x{height}, se esperaba 1024x1024")

# Configurar número de filas y columnas
rows, cols = 3, 3

# Calcular tamaño de cada celda
cell_width = width // cols   # 341 píxeles aprox
cell_height = height // rows # 341 píxeles aprox

# Ajustar posibles píxeles sobrantes (por redondeo)
for i in range(rows):
    for j in range(cols):
        left = j * cell_width
        top = i * cell_height
        right = left + cell_width if j < cols - 1 else width
        bottom = top + cell_height if i < rows - 1 else height

        cropped = img.crop((left, top, right, bottom))
        output_file = os.path.join(output_folder, f"avatar_{i*cols + j + 1}.png")
        cropped.save(output_file)

        print(f"Guardado: {output_file}")

print("Corte completado en 9 imágenes.")
