import os

def gen_html():
    brands = [
        ("aston-martin", "Aston Martin", "astonmartin"),
        ("bentley", "Bentley", "bentley"),
        ("bmw", "BMW", "bmw"),
        ("bugatti", "Bugatti", "bugatti"),
        ("cadillac", "Cadillac", "cadillac"),
        ("ferrari", "Ferrari", "ferrari"),
        ("koenigsegg", "Koenigsegg", "koenigsegg"),
        ("lamborghini", "Lamborghini", "lamborghini"),
        ("mclaren", "McLaren", "mclaren"),
        ("mercedes", "Mercedes", "mercedes"),
        ("pagani", "Pagani", "pagani"),
        ("porsche", "Porsche", "porsche"),
        ("rolls-royce", "Rolls-Royce", "rollsroyce"),
        ("toyota", "Toyota", "toyota")
    ]
    
    brands_html = ""
    for data_brand, display_name, icon_name in brands:
        brands_html += f'''
            <button class="brand-card" data-filter="{data_brand}">
                <div class="brand-logo-wrapper">
                    <img src="https://cdn.simpleicons.org/{icon_name}/white" alt="{display_name} Logo" class="brand-logo">
                </div>
                <h3 class="brand-name">{display_name.upper()}</h3>
                <span class="brand-action">Explore Models</span>
            </button>'''

    cars = [
        # ultra-luxury
        ("rolls-royce", "images/rollsroyce_phantom.jpg", "PRESTIGE", "Rolls-Royce Phantom", "₹8.99 Crore", "6749cc V12", "563 bhp | 900 Nm", "5.4s", "8-Speed AT, RWD"),
        ("lamborghini", "images/lamborghini_revuelto.png", "V12 HYBRID", "Lamborghini Revuelto", "₹8.89 Crore", "6498cc V12", "1015 bhp | 725 Nm", "2.5s", "8-Speed DCT, AWD"),
        ("mercedes", "images/mercedes_g_class.jpg", "ELITE SUV", "Mercedes-AMG G63", "₹4.00 Crore", "3982cc V8", "577 bhp | 850 Nm", "4.5s", "9-Speed AT, AWD"),
        ("porsche", "images/porsche.jpg", "TRACK TOY", "Porsche 911 GT3 RS", "₹3.51 Crore", "3996cc Flat-6", "518 bhp | 465 Nm", "3.2s", "7-Speed PDK, RWD"),
        ("bugatti", "images/bugatti_bolide.jpg", "TRACK MONSTER", "Bugatti Bolide", "Est. ₹40.00 Crore", "8.0L W16", "1850 bhp | 1850 Nm", "2.1s", "7-Speed DSG, AWD"),
        ("koenigsegg", "images/jesko.jpg", "HYPERCAR", "Koenigsegg Jesko", "Est. ₹35.00 Crore", "5.0L V8", "1600 bhp | 1500 Nm", "2.5s", "9-Speed LST, RWD"),
        ("pagani", "images/pagani_huayra.jpg", "ART PIECE", "Pagani Huayra", "Est. ₹30.00 Crore", "6.0L V12", "730 bhp | 1000 Nm", "3.2s", "7-Speed Seq, RWD"),
        ("mclaren", "images/mclaren_p1.jpg", "HYBRID HYPER", "McLaren P1", "Est. ₹25.00 Crore", "3.8L V8 Hybrid", "903 bhp | 900 Nm", "2.8s", "7-Speed DCT, RWD"),
        ("ferrari", "images/ferrari_f40.jpg", "LEGEND", "Ferrari F40", "Est. ₹20.00 Crore", "2.9L V8", "471 bhp | 577 Nm", "4.1s", "5-Speed Manual, RWD"),
        ("aston-martin", "images/Aston Martin Vantage.jpg", "GRAND TOURER", "Aston Martin Vantage", "₹3.77 Crore", "3982cc V8", "656 bhp | 800 Nm", "3.5s", "8-Speed AT, AWD"),
        ("bentley", "images/BENTLEY CONTINENTAL GT poster design.jpg", "LUXURY GT", "Bentley Continental GT", "₹5.23 Crore", "3996cc V8", "550 bhp | 660 Nm", "4.0s", "8-Speed DCT, AWD"),
        ("lamborghini", "images/Lamborghini Huracán.jpg", "V10 SUPERCAR", "Lamborghini Huracán", "₹3.54 Crore", "5204cc V10", "631 bhp | 600 Nm", "2.9s", "7-Speed DCT, AWD"),
        ("bugatti", "images/Bugatti Chiron.jpg", "HYPERCAR LEGEND", "Bugatti Chiron", "Est. ₹19.21 Crore", "8.0L W16", "1500 bhp | 1600 Nm", "2.5s", "7-Speed DCT, AWD"),
        ("koenigsegg", "images/Black Koenigsegg Agera 4K Wallpaper _ Ultimate Hypercar Aesthetic 🖤🔥.jpg", "HYPERCAR", "Koenigsegg Agera", "Est. ₹25.00 Crore", "5.0L V8", "940 bhp | 1100 Nm", "2.8s", "7-Speed DCT, RWD"),
        ("pagani", "images/Pagani Zonda R poster.jpg", "TRACK ONLY", "Pagani Zonda R", "Est. ₹20.00 Crore", "6.0L V12", "740 bhp | 710 Nm", "2.7s", "6-Speed Seq, RWD"),
        ("aston-martin", "images/aston martin valhalla digital poster design.jpg", "HYBRID HYPERCAR", "Aston Martin Valhalla", "Est. ₹18.00 Crore", "4.0L V8 Hybrid", "937 bhp | 1000 Nm", "2.5s", "8-Speed DCT, AWD")
    ]
    
    luxury_cars = [
        ("mercedes", "images/mercedes_amg_gt.jpg", "SPORTS CAR", "Mercedes-AMG GT", "₹2.50 Crore", "3982cc V8", "577 bhp | 800 Nm", "3.2s", "9-Speed AT, AWD"),
        ("bmw", "images/bmw.jpg", "COUPE", "BMW M4 Competition", "₹1.55 Crore", "2993cc Inline-6", "530 bhp | 650 Nm", "3.5s", "8-Speed AT, AWD"),
        ("cadillac", "images/cadillac_escalade.jpg", "LUXURY SUV", "Cadillac Escalade", "Est. ₹1.50 Crore", "6162cc V8", "420 bhp | 623 Nm", "6.1s", "10-Speed AT, 4WD"),
        ("toyota", "images/toyota_supra.jpg", "JDM LEGEND", "Toyota Supra MK4", "Est. ₹1.20 Crore", "2997cc Inline-6", "320 bhp | 427 Nm", "4.6s", "6-Speed Manual, RWD"),
        ("bmw", "images/bmw_m3_gtr.jpg", "HOMOLOGATION", "BMW M3 GTR", "Est. ₹2.00 Crore", "3997cc V8", "380 bhp | 390 Nm", "4.7s", "6-Speed Manual, RWD")
    ]

    actions = '<div class="card-actions"><button class="btn-cart" title="Add to Cart"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path><line x1="3" y1="6" x2="21" y2="6"></line><path d="M16 10a4 4 0 0 1-8 0"></path></svg> Add to Cart</button><button class="btn-favorite" aria-label="Add to Favorites"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="heart-icon"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg></button></div>'

    def get_car_html(c):
        brand, img, tag, title, price, eng, pwr, zero, drv = c
        return f'''
                <article class="car-card" data-brand="{brand}">
                    <div class="card-img-wrapper">
                        <img src="{img}" alt="{title}" loading="lazy">
                        <span class="card-tag">{tag}</span>
                    </div>
                    <div class="card-content">
                        <h4 class="car-name">{title}</h4>
                        <p class="car-price">{price}</p>
                        <div class="specs-grid">
                            <div class="spec-item"><span class="spec-label">ENGINE</span><span class="spec-value">{eng}</span></div>
                            <div class="spec-item"><span class="spec-label">POWER / TORQUE</span><span class="spec-value">{pwr}</span></div>
                            <div class="spec-item"><span class="spec-label">0-100 KM/H</span><span class="spec-value">{zero}</span></div>
                            <div class="spec-item"><span class="spec-label">DRIVETRAIN</span><span class="spec-value">{drv}</span></div>
                        </div>
                        {actions}
                    </div>
                </article>'''

    ultra_html = "".join(get_car_html(c) for c in cars)
    lux_html = "".join(get_car_html(c) for c in luxury_cars)

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="Explore the ultimate collection of the world's fastest cars including Koenigsegg Jesko, BMW M4 G82, and Porsche 911 GT3 RS at Fast & Furious Hub.">
    <title>Fast & Furious Hub - The Ultimate Supercar Collection</title>
    <!-- Google Fonts for racing and premium feel -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <!-- Header Navigation -->
    <header class="header">
        <div class="logo">FAST & <span class="highlight">FURIOUS</span> HUB</div>
        <nav class="nav-links">
            <a href="#home" class="active">Home</a>
            <a href="#brands">Brands</a>
            <a href="#fleet">Fleet</a>
            <a href="#about">Specs</a>
            <a href="#login" class="btn-login">Login</a>
        </nav>
    </header>

    <!-- Hero Section -->
    <section id="home" class="hero">
        <video class="hero-video" autoplay loop muted playsinline>
            <source src="images/herovideo.mp4" type="video/mp4">
            Your browser does not support the video tag.
        </video>
        <div class="hero-overlay"></div>
        <div class="hero-content">
            <span class="hero-tagline">THE ULTIMATE COLLECTION</span>
            <h1 class="hero-title">FAST & <span class="highlight">FURIOUS</span> HUB</h1>
            <p class="hero-subtitle">Explore the World's Fastest Cars</p>
            <div class="hero-buttons">
                <a href="#fleet" class="btn btn-primary" id="btn-explore">Explore Fleet</a>
                <a href="#about" class="btn btn-secondary" id="btn-specs">View Performance</a>
            </div>
        </div>
    </section>

    <!-- Brand Selection Section -->
    <section id="brands" class="brands-section">
        <div class="section-header">
            <h2 class="section-title">SELECT A BRAND</h2>
            <div class="section-divider"></div>
        </div>
        <div class="brands-grid">
            <button class="brand-card active" data-filter="all">
                <div class="brand-logo-wrapper">
                    <svg viewBox="0 0 24 24" class="brand-logo" fill="white">
                        <path d="M4 4h6v6H4zm10 0h6v6h-6zM4 14h6v6H4zm10 0h6v6h-6z" />
                    </svg>
                </div>
                <h3 class="brand-name">ALL BRANDS</h3>
                <span class="brand-action">Show Everything</span>
            </button>{brands_html}
        </div>
    </section>

    <!-- Vehicle Showroom Section -->
    <section id="fleet" class="fleet-section">
        <div class="section-header">
            <h2 class="section-title">VEHICLE SHOWROOM</h2>
            <p class="section-subtitle">Explore our handpicked fleet of exotics and performance machines</p>
            <div class="section-divider"></div>
        </div>

        <!-- Sub-section: Ultra-Luxury -->
        <div class="showroom-category">
            <h3 class="category-title">ULTRA-LUXURY COLLECTION</h3>
            <p class="category-description">The absolute pinnacle of automotive engineering, rare performance, and prestige.</p>
            <div class="cars-grid">{ultra_html}
            </div>
        </div>

        <!-- Sub-section: Luxury -->
        <div class="showroom-category">
            <h3 class="category-title">LUXURY COLLECTION</h3>
            <p class="category-description">Exceptional styling, track-inspired engineering, and refined daily luxury.</p>
            <div class="cars-grid">{lux_html}
            </div>
        </div>
    </section>

    <!-- Login Section -->
    <section id="login" class="login-section">
        <div class="login-container">
            <h2 class="login-title">ACCESS <span class="highlight">PORTAL</span></h2>
            <p class="login-subtitle">Enter your credentials to continue</p>
            <form class="login-form">
                <div class="input-group">
                    <label for="name">Name</label>
                    <input type="text" id="name" name="name" placeholder="John Doe" required>
                </div>
                <div class="input-group">
                    <label for="age">Age</label>
                    <input type="number" id="age" name="age" placeholder="25" required min="18">
                </div>
                <div class="input-group">
                    <label for="email">Email Address</label>
                    <input type="email" id="email" name="email" placeholder="john@example.com" required>
                </div>
                <button type="submit" class="btn btn-primary btn-submit">Secure Login</button>
            </form>
        </div>
    </section>

    <!-- Footer -->
    <footer class="footer">
        <p>&copy; 2026 Fast & Furious Hub. Built for Speed.</p>
        <p class="footer-sub">All trademarks and copyrights belong to their respective manufacturers.</p>
    </footer>

    <!-- Brand Filtering Script -->
    <script>
        document.addEventListener('DOMContentLoaded', () => {{
            const filterButtons = document.querySelectorAll('.brand-card');
            const carCards = document.querySelectorAll('.car-card');
            const categories = document.querySelectorAll('.showroom-category');
            const showroomSection = document.getElementById('fleet');

            setTimeout(() => {{
                carCards.forEach(card => card.classList.add('show'));
            }}, 100);

            filterButtons.forEach(button => {{
                button.addEventListener('click', (e) => {{
                    e.preventDefault();
                    const filterValue = button.getAttribute('data-filter');
                    const isActive = button.classList.contains('active');
                    let targetFilter = filterValue;
                    if (isActive && filterValue !== 'all') {{
                        targetFilter = 'all';
                    }}

                    filterButtons.forEach(btn => {{
                        if (btn.getAttribute('data-filter') === targetFilter) {{
                            btn.classList.add('active');
                        }} else {{
                            btn.classList.remove('active');
                        }}
                    }});

                    carCards.forEach(card => {{
                        const brand = card.getAttribute('data-brand');
                        if (targetFilter === 'all' || brand === targetFilter) {{
                            card.classList.remove('hidden');
                            setTimeout(() => {{ card.classList.add('show'); }}, 30);
                        }} else {{
                            card.classList.remove('show');
                            setTimeout(() => {{
                                if (!card.classList.contains('show')) {{ card.classList.add('hidden'); }}
                            }}, 400);
                        }}
                    }});

                    setTimeout(() => {{
                        categories.forEach(category => {{
                            const totalCards = category.querySelectorAll('.car-card').length;
                            const hiddenCards = category.querySelectorAll('.car-card.hidden').length;
                            if (totalCards === hiddenCards) {{
                                category.classList.add('category-hidden');
                            }} else {{
                                category.classList.remove('category-hidden');
                            }}
                        }});
                    }}, 410);

                    if (showroomSection) {{
                        showroomSection.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
                    }}
                }});
            }});
        }});
    </script>
</body>
</html>'''

    with open(r"c:\Users\Dell\Documents\my website\index.html", "w", encoding="utf-8") as f:
        f.write(html)

if __name__ == "__main__":
    gen_html()
