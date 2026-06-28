import os
import re

html_path = 'index.html'
images_dir = 'images'

# Read HTML
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Fix Encoding
# The corrupted symbol might be 'â‚¹' or 'â,¹' or 'Est. â‚¹'
content = content.replace('â‚¹', '₹')
content = content.replace('â,¹', '₹')
content = content.replace('Est. ₹', '₹')
content = content.replace('Est. â‚¹', '₹')
content = content.replace('Est. â,¹', '₹')

# 2. Update Pricing
pricing_updates = [
    (r'(?i)(Bugatti Bolide.*?<p[^>]*class="car-price"[^>]*>)[^<]+', r'\g<1>₹38.8 Crore'),
    (r'(?i)(Bugatti Chiron.*?<p[^>]*class="car-price"[^>]*>)[^<]+', r'\g<1>₹19.21 Crore'),
    (r'(?i)(Koenigsegg Agera.*?<p[^>]*class="car-price"[^>]*>)[^<]+', r'\g<1>₹25.00 Crore'),
    (r'(?i)(Koenigsegg Jesko.*?<p[^>]*class="car-price"[^>]*>)[^<]+', r'\g<1>₹25.00 Crore'),
    (r'(?i)(Pagani Zonda R.*?<p[^>]*class="car-price"[^>]*>)[^<]+', r'\g<1>₹20.00 Crore'),
    (r'(?i)(Pagani Huayra.*?<p[^>]*class="car-price"[^>]*>)[^<]+', r'\g<1>₹20.00 Crore'),
    (r'(?i)(Rolls-Royce Phantom.*?<p[^>]*class="car-price"[^>]*>)[^<]+', r'\g<1>₹8.99 Crore'),
]

for pattern, repl in pricing_updates:
    content = re.sub(pattern, repl, content, flags=re.DOTALL)

# 3. Fix Image Links
# Let's get actual files in the images/ directory
actual_files = os.listdir(images_dir)

# Find all img src tags
img_tags = re.findall(r'<img[^>]+src="([^"]+)"', content)

for src in img_tags:
    if src.startswith('images/'):
        filename = src.replace('images/', '')
        
        # If the file does not exist, try to find a match
        if filename not in actual_files:
            # Try to find best match based on simple name matching
            name_no_ext = os.path.splitext(filename)[0].lower()
            best_match = None
            
            for actual in actual_files:
                actual_no_ext = os.path.splitext(actual)[0].lower()
                
                # Check if words match (e.g., 'rollsroyce_phantom' matches 'rollsroyce_phantom')
                # Replace underscores and hyphens with spaces for comparison
                search_name = name_no_ext.replace('_', ' ').replace('-', ' ')
                actual_compare = actual_no_ext.replace('_', ' ').replace('-', ' ')
                
                if search_name in actual_compare or actual_compare in search_name:
                    best_match = actual
                    break
            
            if best_match:
                content = content.replace(src, f'images/{best_match}')
                print(f"Replaced {src} with images/{best_match}")
            else:
                print(f"Could not find match for {src}")

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Done.")
