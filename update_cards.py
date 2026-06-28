import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Pattern to match the specs-grid and the card-actions and replace with new button
pattern = r'<div class="specs-grid">.*?</div>\s*<div class="card-actions">.*?</div>'
replacement = '<div class="card-actions"><button class="btn btn-primary btn-add-cart" style="width: 100%; border-radius: 12px; font-size: 1rem; padding: 1rem;">Add to Cart</button></div>'

new_content = re.sub(pattern, replacement, content, flags=re.DOTALL)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Car cards updated successfully.")
