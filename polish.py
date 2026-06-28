import re

html_path = 'index.html'
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace(
    'family=Outfit:wght@300;400;600;800&family=Space+Grotesk:wght@400;700',
    'family=Inter:wght@300;400;500;600;700&family=Poppins:wght@400;500;600;700'
)
with open(html_path, 'w', encoding='utf-8') as f:
    f.write(content)

css_path = 'style.css'
with open(css_path, 'r', encoding='utf-8') as f:
    css = f.read()

css = css.replace("--font-title: 'Space Grotesk', sans-serif;", "--font-title: 'Poppins', sans-serif;")
css = css.replace("--font-body: 'Outfit', sans-serif;", "--font-body: 'Inter', sans-serif;")

css = re.sub(r'html\s*\{\s*scroll-behavior:\s*smooth;\s*background-color:\s*var\(--bg-primary\);\s*\}',
             'html {\n    scroll-behavior: smooth;\n}', css)

css = re.sub(r'body\s*\{\s*background-color:\s*var\(--bg-primary\);',
             'body {\n    background: linear-gradient(135deg, #0f0f12 0%, #1a1a24 100%);\n    background-attachment: fixed;', css)

css = re.sub(r'(h1,\s*h2,\s*h3,\s*h4\s*\{[^}]+)font-weight:\s*700;',
             r'\1font-weight: 600;', css)

css = re.sub(r'(\.brands-section\s*\{[^}]+)background-color:\s*var\(--bg-primary\);',
             r'\1background-color: transparent;', css)

css = re.sub(r'(\.fleet-section\s*\{[^}]+)background-color:\s*var\(--bg-secondary\);',
             r'\1background-color: rgba(255, 255, 255, 0.02);', css)

css = re.sub(r'(\.login-section\s*\{[^}]+)background-color:\s*var\(--bg-primary\);',
             r'\1background-color: transparent;', css)

css = re.sub(r'(\.footer\s*\{[^}]+)background-color:\s*var\(--bg-primary\);',
             r'\1background-color: transparent;', css)

css = re.sub(r'(\.car-price\s*\{[^}]+)font-size:\s*1.3rem;\s*font-weight:\s*700;',
             r'\1font-size: 1.2rem;\n    font-weight: 600;', css)

css = re.sub(r'(\.spec-value\s*\{[^}]+)font-weight:\s*700;',
             r'\1font-weight: 600;', css)

with open(css_path, 'w', encoding='utf-8') as f:
    f.write(css)

print("Polished website.")
