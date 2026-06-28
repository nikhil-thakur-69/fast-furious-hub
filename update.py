import re

# Update index.html
html_path = 'index.html'
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

pattern = r'<button class="btn-card btn-inquire" id="btn-inquire-[^"]+">Inquire Details</button>'
replacement = '''<div class="card-actions">
                            <button class="btn-cart" title="Add to Cart">
                                <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                    <path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path>
                                    <line x1="3" y1="6" x2="21" y2="6"></line>
                                    <path d="M16 10a4 4 0 0 1-8 0"></path>
                                </svg>
                                Add to Cart
                            </button>
                            <button class="btn-favorite" aria-label="Add to Favorites">
                                <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="heart-icon">
                                    <path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path>
                                </svg>
                            </button>
                        </div>'''

new_content = re.sub(pattern, replacement, content)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

# Update style.css
css_path = 'style.css'
with open(css_path, 'r', encoding='utf-8') as f:
    css_content = f.read()

css_addition = '''
/* E-commerce Card Actions */
.card-actions {
    display: flex;
    gap: 0.75rem;
    margin-top: auto;
}

.btn-cart {
    flex: 1;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0.5rem;
    padding: 0.85rem;
    background-color: transparent;
    border: 1px solid var(--border-color);
    border-radius: 12px;
    color: var(--text-main);
    font-family: var(--font-title);
    font-size: 0.9rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    cursor: pointer;
    transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
}

.btn-cart:hover {
    background-color: var(--primary);
    border-color: var(--primary);
    box-shadow: 0 4px 15px var(--primary-glow);
    color: #fff;
}

.btn-favorite {
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 0 1rem;
    background-color: transparent;
    border: 1px solid var(--border-color);
    border-radius: 12px;
    color: var(--text-muted);
    cursor: pointer;
    transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
}

.btn-favorite:hover {
    border-color: #ff4d4d;
    background-color: rgba(255, 77, 77, 0.05);
    color: #ff4d4d;
    box-shadow: 0 4px 15px rgba(255, 77, 77, 0.2);
}

.btn-favorite:hover .heart-icon {
    fill: #ff4d4d;
    stroke: #ff4d4d;
}

.heart-icon {
    transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
}
'''

if '/* E-commerce Card Actions */' not in css_content:
    css_content = css_content.replace('/* Footer Section */', css_addition + '\n/* Footer Section */')
    with open(css_path, 'w', encoding='utf-8') as f:
        f.write(css_content)

print("Updated index.html and style.css")
