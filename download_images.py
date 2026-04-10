import json
import urllib.request
import os
from urllib.parse import urlparse

def download_image(url, filename):
    """Download an image from URL and save it locally."""
    try:
        # Create the full path
        file_path = os.path.join('static', 'images', filename)
        
        # Download the image
        urllib.request.urlretrieve(url, file_path)
        print(f"Downloaded: {filename}")
        return True
    except Exception as e:
        print(f"Error downloading {filename}: {e}")
        return False

def update_automobile_parts_images():
    """Download images for automobile parts and update JSON file."""
    
    # Image URLs for different automobile parts (using free placeholder services)
    part_images = {
        "brake_pad_set.jpg": "https://via.placeholder.com/400x300/8B4513/FFFFFF?text=Brake+Pad+Set",
        "oil_filter.jpg": "https://via.placeholder.com/400x300/FFD700/000000?text=Oil+Filter",
        "spark_plug.jpg": "https://via.placeholder.com/400x300/FF6347/FFFFFF?text=Spark+Plug",
        "air_filter.jpg": "https://via.placeholder.com/400x300/87CEEB/000000?text=Air+Filter",
        "alternator.jpg": "https://via.placeholder.com/400x300/696969/FFFFFF?text=Alternator",
        "battery.jpg": "https://via.placeholder.com/400x300/000000/FFFFFF?text=Car+Battery",
        "radiator.jpg": "https://via.placeholder.com/400x300/C0C0C0/000000?text=Radiator",
        "fuel_pump.jpg": "https://via.placeholder.com/400x300/8B0000/FFFFFF?text=Fuel+Pump",
        "water_pump.jpg": "https://via.placeholder.com/400x300/4682B4/FFFFFF?text=Water+Pump",
        "timing_belt.jpg": "https://via.placeholder.com/400x300/2F4F4F/FFFFFF?text=Timing+Belt",
        "transmission_fluid.jpg": "https://via.placeholder.com/400x300/FF4500/FFFFFF?text=Transmission+Fluid",
        "engine_oil.jpg": "https://via.placeholder.com/400x300/8B4513/FFFFFF?text=Engine+Oil",
        "coolant.jpg": "https://via.placeholder.com/400x300/00CED1/000000?text=Coolant",
        "fuel_filter.jpg": "https://via.placeholder.com/400x300/DAA520/000000?text=Fuel+Filter",
        "ac_compressor.jpg": "https://via.placeholder.com/400x300/708090/FFFFFF?text=AC+Compressor",
        "ps_pump.jpg": "https://via.placeholder.com/400x300/556B2F/FFFFFF?text=Power+Steering+Pump",
        "shock_absorber.jpg": "https://via.placeholder.com/400x300/B22222/FFFFFF?text=Shock+Absorber",
        "brake_rotor.jpg": "https://via.placeholder.com/400x300/A52A2A/FFFFFF?text=Brake+Rotor",
        "brake_caliper.jpg": "https://via.placeholder.com/400x300/8B0000/FFFFFF?text=Brake+Caliper",
        "brake_master_cylinder.jpg": "https://via.placeholder.com/400x300/DC143C/FFFFFF?text=Brake+Master+Cylinder"
    }
    
    print("Downloading automobile part images...")
    
    # Download all images
    for filename, url in part_images.items():
        download_image(url, filename)
    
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
    print("All images downloaded and JSON file updated.")

if __name__ == "__main__":
    update_automobile_parts_images()