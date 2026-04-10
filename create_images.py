import json
import os
from PIL import Image, ImageDraw, ImageFont

def create_placeholder_image(text, filename, width=400, height=300, bg_color='lightgray', text_color='black'):
    """Create a simple placeholder image with text."""
    try:
        # Create image
        img = Image.new('RGB', (width, height), bg_color)
        draw = ImageDraw.Draw(img)
        
        # Try to use a default font, fallback to basic if not available
        try:
            font = ImageFont.truetype("arial.ttf", 24)
        except:
            font = ImageFont.load_default()
        
        # Calculate text position to center it
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        
        # Draw text
        draw.text((x, y), text, fill=text_color, font=font)
        
        # Save image
        file_path = os.path.join('static', 'images', filename)
        img.save(file_path)
        print(f"Created placeholder image: {filename}")
        return True
    except Exception as e:
        print(f"Error creating {filename}: {e}")
        return False

def create_automobile_part_images():
    """Create placeholder images for automobile parts and update JSON file."""
    
    # Define images to create with colors that represent each part
    part_images = [
        ("Brake Pad Set", "brake_pad_set.jpg", "#8B4513", "white"),  # Brown
        ("Oil Filter", "oil_filter.jpg", "#FFD700", "black"),         # Gold
        ("Spark Plug", "spark_plug.jpg", "#FF6347", "white"),         # Tomato
        ("Air Filter", "air_filter.jpg", "#87CEEB", "black"),         # Sky Blue
        ("Alternator", "alternator.jpg", "#696969", "white"),         # Dim Gray
        ("Car Battery", "battery.jpg", "#000000", "white"),           # Black
        ("Radiator", "radiator.jpg", "#C0C0C0", "black"),            # Silver
        ("Fuel Pump", "fuel_pump.jpg", "#8B0000", "white"),          # Dark Red
        ("Water Pump", "water_pump.jpg", "#4682B4", "white"),        # Steel Blue
        ("Timing Belt", "timing_belt.jpg", "#2F4F4F", "white"),      # Dark Slate Gray
        ("Transmission\\nFluid", "transmission_fluid.jpg", "#FF4500", "white"),  # Orange Red
        ("Engine Oil", "engine_oil.jpg", "#8B4513", "white"),        # Saddle Brown
        ("Coolant", "coolant.jpg", "#00CED1", "black"),              # Dark Turquoise
        ("Fuel Filter", "fuel_filter.jpg", "#DAA520", "black"),      # Goldenrod
        ("AC Compressor", "ac_compressor.jpg", "#708090", "white"),  # Slate Gray
        ("Power Steering\\nPump", "ps_pump.jpg", "#556B2F", "white"), # Dark Olive Green
        ("Shock Absorber", "shock_absorber.jpg", "#B22222", "white"), # Fire Brick
        ("Brake Rotor", "brake_rotor.jpg", "#A52A2A", "white"),      # Brown
        ("Brake Caliper", "brake_caliper.jpg", "#8B0000", "white"),  # Dark Red
        ("Brake Master\\nCylinder", "brake_master_cylinder.jpg", "#DC143C", "white")  # Crimson
    ]
    
    print("Creating automobile part placeholder images...")
    
    # Create all images
    for text, filename, bg_color, text_color in part_images:
        create_placeholder_image(text, filename, bg_color=bg_color, text_color=text_color)
    
    # Load the JSON file
    with open('automobileParts.json', 'r') as f:
        parts_data = json.load(f)
    
    # Map part names to image files
    image_mapping = {
        "Brake Pad Set": "brake_pad_set.jpg",
        "Oil Filter": "oil_filter.jpg",
        "Spark Plug": "spark_plug.jpg",
        "Air Filter": "air_filter.jpg",
        "Alternator": "alternator.jpg",
        "Battery": "battery.jpg",
        "Radiator": "radiator.jpg",
        "Fuel Pump": "fuel_pump.jpg",
        "Water Pump": "water_pump.jpg",
        "Timing Belt": "timing_belt.jpg",
        "Transmission Fluid": "transmission_fluid.jpg",
        "Engine Oil": "engine_oil.jpg",
        "Coolant": "coolant.jpg",
        "Fuel Filter": "fuel_filter.jpg",
        "Air Conditioning Compressor": "ac_compressor.jpg",
        "Power Steering Pump": "ps_pump.jpg",
        "Shock Absorber": "shock_absorber.jpg",
        "Brake Rotor": "brake_rotor.jpg",
        "Brake Caliper": "brake_caliper.jpg",
        "Brake Master Cylinder": "brake_master_cylinder.jpg"
    }
    
    # Update image URLs in the data
    for part in parts_data:
        part_name = part["name"]
        if part_name in image_mapping:
            # Update to local URL
            part["image_url"] = f"/static/images/{image_mapping[part_name]}"
            print(f"Updated image URL for: {part_name}")
    
    # Save the updated JSON file
    with open('automobileParts.json', 'w') as f:
        json.dump(parts_data, f, indent=2)
    
    print("\nImage URLs updated successfully!")
    print("All placeholder images created and JSON file updated.")

if __name__ == "__main__":
    create_automobile_part_images()