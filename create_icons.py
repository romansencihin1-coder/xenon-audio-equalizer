from PIL import Image as PILImage, ImageDraw
import os
import math

def create_icon(size, path):
    img = PILImage.new('RGBA', (size, size), (13, 13, 13, 255))
    draw = ImageDraw.Draw(img)
    
    center = size // 2
    radius = size // 2 - 4
    
    draw.ellipse([center - radius, center - radius, center + radius, center + radius], 
                 fill=(0, 20, 30, 255), outline=(0, 240, 255, 255), width=max(1, size // 128))
    
    inner_radius = radius - max(5, size // 48)
    draw.ellipse([center - inner_radius, center - inner_radius, center + inner_radius, center + inner_radius], 
                 outline=(161, 0, 255, 200), width=max(1, size // 256))
    
    for i in range(8):
        angle = i * 45
        x1 = center + int((inner_radius - max(5, size // 48)) * math.cos(math.radians(angle)))
        y1 = center + int((inner_radius - max(5, size // 48)) * math.sin(math.radians(angle)))
        x2 = center + int((radius - max(2, size // 256)) * math.cos(math.radians(angle)))
        y2 = center + int((radius - max(2, size // 256)) * math.sin(math.radians(angle)))
        draw.line([x1, y1, x2, y2], fill=(0, 240, 255, 255), width=max(1, size // 170))
    
    core_size = max(4, size // 64)
    draw.ellipse([center - core_size, center - core_size, center + core_size, center + core_size], 
                 fill=(161, 0, 255, 255))
    
    img.save(path)

sizes = {
    'mipmap-mdpi': 48,
    'mipmap-hdpi': 72,
    'mipmap-xhdpi': 96,
    'mipmap-xxhdpi': 144,
    'mipmap-xxxhdpi': 192,
}

for folder, size in sizes.items():
    create_icon(size, f'res/{folder}/ic_launcher.png')

create_icon(512, 'icon.png')
print("Icons created successfully!")