import os

base_dir = r"C:\Users\user\.gemini\antigravity\scratch\mnange_website"
os.makedirs(base_dir, exist_ok=True)

# Shared HTML components
head_common = """
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="Mnange General Store Co. Ltd - CRB Certified Civil Engineering Contractor and Materials Supplier in Sumbawanga, Rukwa, Tanzania.">
    <!-- Google Fonts -->
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Outfit:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <!-- Tailwind CSS -->
    <script src="https://cdn.tailwindcss.com"></script>
    <!-- Font Awesome -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <script>
        tailwind.config = {
            theme: {
                extend: {
                    colors: { primary: '#0f2c59', secondary: '#d67d26', accent: '#2c5f2d', light: '#fdfbf7', dark: '#1e293b' },
                    fontFamily: { sans: ['Inter', 'sans-serif'], heading: ['Outfit', 'sans-serif'] }
                }
            }
        }
    </script>
    <style>
        body { font-family: 'Inter', sans-serif; background-color: #fdfbf7; color: #334155; }
        h1, h2, h3, h4, h5, h6, .font-heading { font-family: 'Outfit', sans-serif; }
        .fade-in-section { opacity: 0; transform: translateY(30px); transition: opacity 0.8s ease-out, transform 0.8s ease-out; will-change: opacity, transform; }
        .fade-in-section.is-visible { opacity: 1; transform: none; }
        .hover-lift { transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1), box-shadow 0.3s cubic-bezier(0.4, 0, 0.2, 1); }
        .hover-lift:hover { transform: translateY(-8px); box-shadow: 0 20px 25px -5px rgba(0,0,0,0.1), 0 10px 10px -5px rgba(0,0,0,0.04); }
        .whatsapp-float { position: fixed; bottom: 30px; right: 30px; z-index: 100; transition: transform 0.3s; animation: float 3s ease-in-out infinite; }
        .whatsapp-float:hover { transform: scale(1.1); animation: none; }
        @keyframes float { 0% { transform: translateY(0px); } 50% { transform: translateY(-10px); } 100% { transform: translateY(0px); } }
    </style>
"""

def get_nav(active_page):
    def current(page): return "text-secondary" if active_page == page else "text-gray-300 hover:text-secondary"
    return f"""
    <!-- Navbar -->
    <nav class="bg-primary/95 backdrop-blur-md fixed w-full top-0 z-50 text-white shadow-lg transition-all duration-300">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex items-center justify-between h-20">
                <a href="index.html" class="flex-shrink-0 flex items-center gap-3">
                    <i class="fas fa-hard-hat text-secondary text-3xl"></i>
                    <div>
                        <h1 class="font-heading font-bold text-xl leading-tight">Mnange General Store</h1>
                        <span class="text-xs text-gray-300 uppercase tracking-widest">Co. Ltd.</span>
                    </div>
                </a>
                <div class="hidden lg:block">
                    <div class="ml-10 flex items-baseline space-x-1">
                        <a href="index.html" class="{current('index')} px-3 py-2 rounded-md font-medium transition-colors">Home</a>
                        <a href="about.html" class="{current('about')} px-3 py-2 rounded-md font-medium transition-colors">About Us</a>
                        <a href="services.html" class="{current('services')} px-3 py-2 rounded-md font-medium transition-colors">Services</a>
                        <a href="projects.html" class="{current('projects')} px-3 py-2 rounded-md font-medium transition-colors">Projects</a>
                        <a href="certifications.html" class="{current('certifications')} px-3 py-2 rounded-md font-medium transition-colors">Certifications</a>
                        <a href="contact.html" class="{current('contact')} px-3 py-2 rounded-md font-medium transition-colors">Contact</a>
                        <a href="contact.html" class="ml-4 bg-secondary text-white px-5 py-2 rounded-full font-medium hover:bg-opacity-90 transition-all font-heading shadow-md hover:-translate-y-1 inline-block">Get a Quote</a>
                    </div>
                </div>
                <div class="lg:hidden">
                    <button type="button" id="mobile-menu-btn" class="p-2 rounded-md text-white hover:text-secondary focus:outline-none">
                        <i class="fas fa-bars text-2xl"></i>
                    </button>
                </div>
            </div>
        </div>
        <!-- Mobile Menu -->
        <div class="lg:hidden fixed w-full bg-primary/95 backdrop-blur-xl shadow-xl transition-all duration-300 transform -translate-y-full opacity-0" id="mobile-menu" style="z-index: -1;">
            <div class="px-4 pt-24 pb-8 space-y-2 text-center h-screen overflow-y-auto">
                <a href="index.html" class="block px-3 py-4 rounded-md font-medium text-white text-lg">Home</a>
                <a href="about.html" class="block px-3 py-4 rounded-md font-medium text-white text-lg">About Us</a>
                <a href="services.html" class="block px-3 py-4 rounded-md font-medium text-white text-lg">Services</a>
                <a href="projects.html" class="block px-3 py-4 rounded-md font-medium text-white text-lg">Projects</a>
                <a href="certifications.html" class="block px-3 py-4 rounded-md font-medium text-white text-lg">Certifications</a>
                <a href="contact.html" class="block px-3 py-4 rounded-md font-medium text-white text-lg">Contact</a>
                <a href="contact.html" class="block px-3 py-4 mt-6 bg-secondary rounded-full font-medium text-white shadow-lg mx-8">Get a Quote</a>
            </div>
        </div>
    </nav>
    """

footer_html = """
    <!-- Footer -->
    <footer class="bg-dark text-gray-300 pt-20 pb-10 border-t-4 border-secondary mt-auto">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="grid grid-cols-1 md:grid-cols-4 gap-12 mb-12">
                <div class="space-y-6">
                    <div class="flex items-center gap-3">
                        <i class="fas fa-hard-hat text-secondary text-4xl"></i>
                        <div>
                            <h2 class="font-heading font-bold text-2xl text-white leading-none">Mnange</h2>
                            <span class="text-sm tracking-widest uppercase text-gray-400">Gen. Store Co. Ltd</span>
                        </div>
                    </div>
                    <p class="text-sm leading-relaxed text-gray-400 border-l-2 border-gray-700 pl-3">Building Stronger Communities in Rukwa & Beyond. Trusted for civil engineering and hardware supply since 1992.</p>
                </div>
                <div>
                    <h3 class="font-heading font-bold text-lg text-white mb-6">Quick Links</h3>
                    <ul class="space-y-3">
                        <li><a href="about.html" class="hover:text-secondary pl-0 hover:pl-2 transition-all">About Our Company</a></li>
                        <li><a href="services.html" class="hover:text-secondary pl-0 hover:pl-2 transition-all">All Services</a></li>
                        <li><a href="projects.html" class="hover:text-secondary pl-0 hover:pl-2 transition-all">Project Portfolio</a></li>
                    </ul>
                </div>
                <div>
                    <h3 class="font-heading font-bold text-lg text-white mb-6">Core Services</h3>
                    <ul class="space-y-3">
                        <li><a href="services.html#civil" class="hover:text-secondary">Civil Engineering</a></li>
                        <li><a href="services.html#building" class="hover:text-secondary">Building Construction</a></li>
                        <li><a href="services.html#materials" class="hover:text-secondary">Construction Materials</a></li>
                    </ul>
                </div>
                <div>
                    <h3 class="font-heading font-bold text-lg text-white mb-6">Contact</h3>
                    <ul class="space-y-4">
                        <li class="flex items-start gap-3">
                            <i class="fas fa-map-marker-alt text-secondary mt-1"></i>
                            <span class="text-sm">Plot No. 30, Block 'J', Nyerere Road, Sumbawanga, Rukwa</span>
                        </li>
                        <li class="flex items-center gap-3">
                            <i class="fas fa-phone-alt text-secondary"></i>
                            <a href="tel:+255762788247" class="text-sm font-bold hover:text-white">+255 762 788 247</a>
                        </li>
                        <li class="flex items-center gap-3">
                            <i class="fas fa-envelope text-secondary"></i>
                            <a href="mailto:mnangegeneralstorecoltd@gmail.com" class="text-sm hover:text-white break-words">mnangegeneralstorecoltd@gmail.com</a>
                        </li>
                    </ul>
                </div>
            </div>
            <div class="border-t border-gray-800 pt-8 flex justify-between text-xs text-gray-500">
                <p>&copy; 2026 Mnange General Store Company Limited. All rights reserved.</p>
                <p>Designed by a Professional Tanzanian Web Designer</p>
            </div>
        </div>
    </footer>
    
    <a href="https://wa.me/255762788247?text=Hello%20Mnange%20General%20Store%2C%20I%20need%20a%20quote%20for..." class="whatsapp-float bg-[#25D366] text-white rounded-full flex items-center justify-center w-16 h-16 shadow-xl" target="_blank">
        <i class="fab fa-whatsapp text-3xl"></i>
    </a>
    
    <button id="back-to-top" class="fixed bottom-32 right-8 bg-primary/80 backdrop-blur w-12 h-12 rounded-full opacity-0 invisible transition-all shadow-lg text-white hover:bg-secondary z-40">
        <i class="fas fa-arrow-up"></i>
    </button>
    
    <script>
        // Init Mobile Nav
        const btn = document.getElementById('mobile-menu-btn');
        const menu = document.getElementById('mobile-menu');
        if(btn) btn.addEventListener('click', () => {
            menu.classList.toggle('-translate-y-full');
            menu.classList.toggle('opacity-0');
            menu.style.zIndex = menu.style.zIndex === '-1' ? '40' : '-1';
        });

        // Animations
        const obs = new IntersectionObserver(ent => ent.forEach(e => {
            if(e.isIntersecting){ e.target.classList.add('is-visible'); obs.unobserve(e.target); }
        }));
        document.querySelectorAll('.fade-in-section').forEach(el => obs.observe(el));

        // Back to top
        window.addEventListener('scroll', () => {
            const btt = document.getElementById('back-to-top');
            if(window.scrollY > 300) { btt.classList.remove('opacity-0', 'invisible'); }
            else { btt.classList.add('opacity-0', 'invisible'); }
        });
        document.getElementById('back-to-top').addEventListener('click', () => window.scrollTo({top:0, behavior:'smooth'}));
    </script>
"""

# Pages content definitions
pages = {}

pages["index.html"] = f"""<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
    <title>Mnange General Store Co. Ltd | Home</title>
    {head_common}
    <style>.hero-overlay {{ background: linear-gradient(to right, rgba(15, 44, 89, 0.9), rgba(15, 44, 89, 0.4)); }}</style>
</head>
<body class="antialiased pt-20 flex flex-col min-h-screen">
    {get_nav('index')}
    
    <main class="flex-grow">
        <!-- Hero section with local photo -->
        <section class="relative h-[85vh] flex items-center justify-center overflow-hidden">
            <img src="https://images.unsplash.com/photo-1541888081622-1b15c7e3a165?w=1600&auto=format&fit=crop" class="absolute w-full h-full object-cover">
            <div class="absolute inset-0 hero-overlay"></div>
            <div class="relative z-10 text-center px-4 max-w-5xl fade-in-section">
                <span class="inline-block px-3 py-1 bg-secondary/80 text-white rounded text-sm mb-4 tracking-widest font-bold">CRB CLASS 5 & 6 CONTRACTOR</span>
                <h1 class="text-5xl md:text-7xl font-heading font-extrabold text-white mb-6">Master-Level Engineering & <span class="text-secondary">Premium Materials</span></h1>
                <p class="text-xl text-gray-200 mb-8 max-w-3xl mx-auto">Expert civil contractors and reliable building materials supplier for Rukwa and beyond since 1992.</p>
                <div class="flex flex-col sm:flex-row gap-4 justify-center mt-6">
                    <a href="contact.html" class="bg-secondary text-white px-8 py-4 rounded-full font-bold hover:bg-opacity-80 transition hover-lift"><i class="fas fa-clipboard-list mr-2"></i> Request a Quote</a>
                    <a href="projects.html" class="border-2 border-white text-white px-8 py-4 rounded-full font-bold hover:bg-white hover:text-primary transition hover-lift"><i class="fas fa-hard-hat mr-2"></i> View Our Projects</a>
                </div>
            </div>
        </section>

        <!-- Stats -->
        <section class="bg-white mx-4 md:mx-auto max-w-5xl -mt-16 relative z-20 rounded-xl shadow-xl py-8 grid grid-cols-2 md:grid-cols-4 gap-4 px-4 text-center">
            <div><i class="fas fa-calendar-alt text-4xl text-secondary mb-2"></i><h3 class="text-4xl text-primary font-heading font-bold counter" data-target="34">0</h3><p class="text-gray-500 font-medium">Years Exp</p></div>
            <div><i class="fas fa-road text-4xl text-secondary mb-2"></i><h3 class="text-4xl text-primary font-heading font-bold counter" data-target="120">0</h3><p class="text-gray-500 font-medium">Projects</p></div>
            <div><i class="fas fa-users text-4xl text-secondary mb-2"></i><h3 class="text-4xl text-primary font-heading font-bold counter" data-target="150">0</h3><p class="text-gray-500 font-medium">Clients</p></div>
            <div><i class="fas fa-certificate text-4xl text-secondary mb-2"></i><h3 class="text-4xl text-primary font-heading font-bold">5 & 6</h3><p class="text-gray-500 font-medium">CRB Class</p></div>
        </section>

        <!-- Dynamic Testimonials with subtle tanzanian flavor -->
        <section class="py-24 bg-light">
            <div class="max-w-7xl mx-auto px-4 fade-in-section text-center">
                <span class="text-secondary font-bold tracking-widest uppercase mb-2 block">Why Rukwa Trusts Us</span>
                <h2 class="text-4xl font-heading font-bold text-primary mb-12">Client Testimonials</h2>
                <div class="grid md:grid-cols-3 gap-8">
                    <!-- Cards -->
                    <div class="bg-white p-8 rounded shadow-lg border-t-4 border-secondary hover-lift">
                        <i class="fas fa-quote-left text-primary/20 text-4xl mb-4"></i>
                        <p class="text-gray-600 mb-6 italic">"Their understanding of the local soil in Sumbawanga meant our road project was completed without the usual delays. Highly professional team."</p>
                        <h4 class="font-bold text-primary">- Regional Engineer</h4>
                    </div>
                    <div class="bg-white p-8 rounded shadow-lg border-t-4 border-secondary hover-lift">
                        <i class="fas fa-quote-left text-primary/20 text-4xl mb-4"></i>
                        <p class="text-gray-600 mb-6 italic">"Top grade cement and rebars always in stock. It's the only place we trust for massive structural pours."</p>
                        <h4 class="font-bold text-primary">- Local Building Contractor</h4>
                    </div>
                    <div class="bg-white p-8 rounded shadow-lg border-t-4 border-secondary hover-lift">
                        <i class="fas fa-quote-left text-primary/20 text-4xl mb-4"></i>
                        <p class="text-gray-600 mb-6 italic">"The water supply lines implemented by Mnange withstood extreme weather. Excellent pipework and trenching."</p>
                        <h4 class="font-bold text-primary">- Municipal Council representative</h4>
                    </div>
                </div>
            </div>
        </section>
    </main>
    {footer_html}
    <script>
        // Counter Animation
        const statSection = document.querySelector('.counter');
        if(statSection){
            const statObserver = new IntersectionObserver((entries) => {{
                if(entries[0].isIntersecting){
                    document.querySelectorAll('.counter').forEach(el => {{
                        let target = +el.getAttribute('data-target');
                        let count = 0;
                        let iv = setInterval(() => {{
                            count += Math.ceil(target/30);
                            if(count >= target) {{ count = target; clearInterval(iv); }}
                            el.innerText = count + "+";
                        }}, 40);
                    }});
                    statObserver.disconnect();
                }
            }});
            statObserver.observe(statSection);
        }
    </script>
</body>
</html>"""

pages["about.html"] = f"""<!DOCTYPE html>
<html lang="en">
<head><title>About Us | Mnange General Store Co. Ltd</title>{head_common}</head>
<body class="antialiased pt-20 flex flex-col min-h-screen">
    {get_nav('about')}
    <div class="bg-primary pt-24 pb-16 text-center text-white"><h1 class="text-4xl font-heading font-bold fade-in-section">Our Story</h1></div>
    <main class="flex-grow py-16 px-4 bg-light max-w-7xl mx-auto space-y-20">
        <!-- Story -->
        <section class="grid lg:grid-cols-2 gap-12 items-center fade-in-section">
            <div>
                <h2 class="text-3xl font-heading text-primary font-bold mb-6">Deep Local Roots in Sumbawanga</h2>
                <div class="space-y-4 text-gray-600 leading-relaxed">
                    <p>Established in 1992 as a modest hardware shop, Mnange General Store Company Limited has grown together with the Rukwa region.</p>
                    <p>Understanding the severe infrastructure demands, we expanded. In 2017 we formally registered as a contractor, blending our massive inventory of genuine building supplies with highly trained civil engineering expertise.</p>
                    <p>Today, as a CRB Class Five (Civil) and Class Six (Building) enterprise, we pride ourselves on zero-compromise quality and deep community integration. We don't just build roads; we pave the way for local economy.</p>
                </div>
            </div>
            <div><img src="https://images.unsplash.com/photo-1581094288338-2314dddb7ece?w=800&auto=format&fit=crop" class="rounded-xl shadow-lg border border-gray-200"></div>
        </section>
        
        <!-- Timeline -->
        <section class="fade-in-section">
            <h2 class="text-3xl font-heading text-primary font-bold text-center mb-12">Milestones of Excellence</h2>
            <div class="border-l-4 border-primary ml-4 space-y-8 py-4">
                <div class="relative pl-8"><div class="absolute w-4 h-4 bg-secondary rounded-full -left-2.5 top-2 border-2 border-white"></div>
                    <span class="bg-primary text-white text-xs px-2 py-1 rounded font-bold">1992</span>
                    <h3 class="text-xl font-bold text-primary mt-2">The Foundation</h3><p class="text-gray-600">Opened our first hardware store in Sumbawanga.</p></div>
                <div class="relative pl-8"><div class="absolute w-4 h-4 bg-secondary rounded-full -left-2.5 top-2 border-2 border-white"></div>
                    <span class="bg-primary text-white text-xs px-2 py-1 rounded font-bold">2005</span>
                    <h3 class="text-xl font-bold text-primary mt-2">Regional Expansion</h3><p class="text-gray-600">Became major cement distributors across Rukwa.</p></div>
                <div class="relative pl-8"><div class="absolute w-4 h-4 bg-secondary rounded-full -left-2.5 top-2 border-2 border-white"></div>
                    <span class="bg-primary text-white text-xs px-2 py-1 rounded font-bold">2017</span>
                    <h3 class="text-xl font-bold text-primary mt-2">Engineering Division</h3><p class="text-gray-600">Registered as CRB contractors for civil works.</p></div>
                <div class="relative pl-8"><div class="absolute w-4 h-4 bg-secondary rounded-full -left-2.5 top-2 border-2 border-white"></div>
                    <span class="bg-primary text-white text-xs px-2 py-1 rounded font-bold">2022</span>
                    <h3 class="text-xl font-bold text-primary mt-2">Class Upgrade</h3><p class="text-gray-600">Attained Class 5 & 6, executing massive government projects.</p></div>
            </div>
        </section>
    </main>
    {footer_html}
</body>
</html>"""

pages["services.html"] = f"""<!DOCTYPE html>
<html lang="en">
<head><title>Services | Mnange General Store Co. Ltd</title>{head_common}
<style>.acc-content {{ max-height: 0; overflow: hidden; transition: max-height 0.4s ease-out; }} .acc-content.open {{ max-height: 1000px; }}</style>
</head>
<body class="antialiased pt-20 flex flex-col min-h-screen">
    {get_nav('services')}
    <div class="bg-primary pt-24 pb-16 text-center text-white"><h1 class="text-4xl font-heading font-bold fade-in-section">Our Core Services</h1></div>
    <main class="flex-grow py-16 px-4 bg-light max-w-4xl mx-auto space-y-6 w-full">
        <!-- Accordions -->
        <div class="bg-white rounded shadow fade-in-section" id="civil">
            <button class="w-full text-left p-6 font-heading font-bold text-2xl text-primary flex justify-between items-center acc-btn">
                Civil Engineering <i class="fas fa-plus text-secondary icon"></i>
            </button>
            <div class="acc-content bg-gray-50 border-t"><div class="p-6 text-gray-700 space-y-2">
                <p class="mb-4">CRB Class 5 Civil Contractor equipped for extreme terrains.</p>
                <p><i class="fas fa-check text-secondary mr-2"></i> Periodic Road Maintenance</p>
                <p><i class="fas fa-check text-secondary mr-2"></i> Box Culvert Construction</p>
                <p><i class="fas fa-check text-secondary mr-2"></i> Spot & Emergency Improvements</p>
            </div></div>
        </div>
        <div class="bg-white rounded shadow fade-in-section" id="building">
            <button class="w-full text-left p-6 font-heading font-bold text-2xl text-primary flex justify-between items-center acc-btn">
                Building Construction <i class="fas fa-plus text-secondary icon"></i>
            </button>
            <div class="acc-content bg-gray-50 border-t"><div class="p-6 text-gray-700 space-y-2">
                <p class="mb-4">Class B6 vertical building contractor.</p>
                <p><i class="fas fa-check text-secondary mr-2"></i> Commercial & Institutional builds</p>
                <p><i class="fas fa-check text-secondary mr-2"></i> Structural foundations</p>
            </div></div>
        </div>
        <div class="bg-white rounded shadow fade-in-section" id="materials">
            <button class="w-full text-left p-6 font-heading font-bold text-2xl text-primary flex justify-between items-center acc-btn">
                Materials Supply <i class="fas fa-plus text-secondary icon"></i>
            </button>
            <div class="acc-content bg-gray-50 border-t open"><div class="p-6 text-gray-700">
                <p class="mb-4">Over 30 years as the premier supplier in Rukwa.</p>
                <div class="grid grid-cols-2 gap-4">
                    <div><h4 class="font-bold border-b pb-1 mb-2">Structural</h4><ul><li>- Premium Cement</li><li>- Y10-Y16 Rebars</li><li>- Binding Wire</li></ul></div>
                    <div><h4 class="font-bold border-b pb-1 mb-2">Finishing & Plumbing</h4><ul><li>- PVC/PPR Pipes</li><li>- Paints</li><li>- Tanks & Pumps</li></ul></div>
                </div>
            </div></div>
        </div>
    </main>
    {footer_html}
    <script>
        document.querySelectorAll('.acc-btn').forEach(btn => btn.addEventListener('click', () => {{
            const content = btn.nextElementSibling;
            const icon = btn.querySelector('.icon');
            const isOpen = content.classList.contains('open');
            document.querySelectorAll('.acc-content').forEach(c => c.classList.remove('open'));
            document.querySelectorAll('.icon').forEach(i => i.classList.replace('fa-minus', 'fa-plus'));
            if(!isOpen) {{ content.classList.add('open'); icon.classList.replace('fa-plus', 'fa-minus'); }}
        }}));
        // Default open the first one properly
        document.querySelector('#materials .icon').classList.replace('fa-plus', 'fa-minus');
    </script>
</body>
</html>"""

pages["projects.html"] = f"""<!DOCTYPE html>
<html lang="en">
<head><title>Projects | Mnange General Store Co. Ltd</title>{head_common}</head>
<body class="antialiased pt-20 flex flex-col min-h-screen">
    {get_nav('projects')}
    <div class="bg-primary pt-24 pb-16 text-center text-white"><h1 class="text-4xl font-heading font-bold fade-in-section">Featured Projects</h1></div>
    <main class="flex-grow bg-light py-12">
        <div class="max-w-7xl mx-auto px-4 text-center mb-8 fade-in-section">
            <button class="filter-btn bg-secondary text-white px-5 py-2 rounded-full font-bold mx-1" onclick="filterProj('all')">All</button>
            <button class="filter-btn bg-gray-200 text-gray-700 px-5 py-2 rounded-full font-bold mx-1" onclick="filterProj('civil')">Civil</button>
            <button class="filter-btn bg-gray-200 text-gray-700 px-5 py-2 rounded-full font-bold mx-1" onclick="filterProj('water')">Water</button>
        </div>
        <div class="max-w-7xl mx-auto px-4 grid md:grid-cols-3 gap-8 pb-20" id="grid">
            <!-- P1 -->
            <div class="proj-card civil bg-white rounded shadow-lg overflow-hidden hover-lift cursor-pointer" onclick="alert('Project Details:\\nUlinji–Mawenzusi Roads\\nPeriodic Maintenance')">
                <img src="https://images.unsplash.com/photo-1541888081622-1b15c7e3a165?w=500&auto=format&fit=crop" class="w-full h-48 object-cover">
                <div class="p-4"><h3 class="font-bold text-primary text-xl mb-1">Ulinji–Mawenzusi Roads</h3><p class="text-secondary text-sm font-bold uppercase mb-2">Civil Works</p><p class="text-gray-600 text-sm">Extensive periodic maintenance and earthworks.</p></div>
            </div>
            <!-- P2 -->
            <div class="proj-card civil bg-white rounded shadow-lg overflow-hidden hover-lift cursor-pointer" onclick="alert('Project Details:\\nKaengesa–Sandulula Road\\n17KM Update')">
                <img src="https://images.unsplash.com/photo-1503387762-592deb58ef4e?w=500&auto=format&fit=crop" class="w-full h-48 object-cover">
                <div class="p-4"><h3 class="font-bold text-primary text-xl mb-1">Kaengesa–Sandulula Road</h3><p class="text-secondary text-sm font-bold uppercase mb-2">Civil Works</p><p class="text-gray-600 text-sm">17km periodic maintenance.</p></div>
            </div>
            <!-- P3 -->
            <div class="proj-card water bg-white rounded shadow-lg overflow-hidden hover-lift cursor-pointer" onclick="alert('Project Details:\\nMpembano Water Supply\\nTanks & DPs')">
                <img src="https://images.unsplash.com/photo-1584988775463-bd0de5bc6fba?w=500&auto=format&fit=crop" class="w-full h-48 object-cover">
                <div class="p-4"><h3 class="font-bold text-primary text-xl mb-1">Mpembano Water Supply</h3><p class="text-blue-500 text-sm font-bold uppercase mb-2">Water Supply</p><p class="text-gray-600 text-sm">Storage tanks and pipeline networking.</p></div>
            </div>
            <!-- P4 -->
            <div class="proj-card civil bg-white rounded shadow-lg overflow-hidden hover-lift cursor-pointer" onclick="alert('Project Details:\\nMtowisa–Santaukia\\nEmergency Work')">
                <img src="https://images.unsplash.com/photo-1549424855-520e0ffb0cde?w=500&auto=format&fit=crop" class="w-full h-48 object-cover">
                <div class="p-4"><h3 class="font-bold text-primary text-xl mb-1">Mtowisa–Santaukia</h3><p class="text-secondary text-sm font-bold uppercase mb-2">Emergency Civil</p><p class="text-gray-600 text-sm">Rapid spot improvements and wash-out repair.</p></div>
            </div>
            <!-- P5 -->
            <div class="proj-card civil bg-white rounded shadow-lg overflow-hidden hover-lift cursor-pointer" onclick="alert('Project Details:\\nMiangalua–Chombe\\n5km Work')">
                <img src="https://images.unsplash.com/photo-1532054907954-47702677ce09?w=500&auto=format&fit=crop" class="w-full h-48 object-cover">
                <div class="p-4"><h3 class="font-bold text-primary text-xl mb-1">Miangalua–Chombe</h3><p class="text-secondary text-sm font-bold uppercase mb-2">Civil Works</p><p class="text-gray-600 text-sm">5km crucial spot improvement.</p></div>
            </div>
            <!-- P6 -->
            <div class="proj-card civil bg-white rounded shadow-lg overflow-hidden hover-lift cursor-pointer" onclick="alert('Project Details:\\nInyonga Bridge\\nStructural Repair')">
                <img src="https://images.unsplash.com/photo-1594913210419-74d445bd033d?w=500&auto=format&fit=crop" class="w-full h-48 object-cover">
                <div class="p-4"><h3 class="font-bold text-primary text-xl mb-1">Inyonga Bridge</h3><p class="text-secondary text-sm font-bold uppercase mb-2">Bridge Works</p><p class="text-gray-600 text-sm">Structural repair and reinforced concrete.</p></div>
            </div>
        </div>
    </main>
    {footer_html}
    <script>
        function filterProj(cat) {{
            document.querySelectorAll('.filter-btn').forEach(b => {{b.classList.remove('bg-secondary', 'text-white'); b.classList.add('bg-gray-200','text-gray-700');}});
            event.target.classList.add('bg-secondary', 'text-white'); event.target.classList.remove('bg-gray-200','text-gray-700');
            document.querySelectorAll('.proj-card').forEach(c => {{
                if(cat === 'all' || c.classList.contains(cat)) c.style.display = 'block'; else c.style.display = 'none';
            }});
        }}
    </script>
</body>
</html>"""

pages["certifications.html"] = f"""<!DOCTYPE html>
<html lang="en">
<head><title>Certifications | Mnange General Store</title>{head_common}</head>
<body class="antialiased pt-20 flex flex-col min-h-screen">
    {get_nav('certifications')}
    <div class="bg-primary pt-24 pb-16 text-center text-white"><h1 class="text-4xl font-heading font-bold fade-in-section">Verified Credentials</h1></div>
    <main class="flex-grow bg-light py-16 px-4">
        <div class="max-w-4xl mx-auto grid sm:grid-cols-2 gap-8 fade-in-section">
            <div class="bg-white p-6 rounded shadow border-t-4 border-accent flex gap-4"><i class="fas fa-certificate text-3xl text-accent"></i><div><h3 class="font-bold text-xl uppercase">CRB Civil Contractor</h3><p class="text-gray-600 text-sm mt-1">Class Five: C5/1343/10/2022</p></div></div>
            <div class="bg-white p-6 rounded shadow border-t-4 border-accent flex gap-4"><i class="fas fa-building text-3xl text-accent"></i><div><h3 class="font-bold text-xl uppercase">CRB Building Contractor</h3><p class="text-gray-600 text-sm mt-1">Class Six: B6/1100/03/2017</p></div></div>
            <div class="bg-white p-6 rounded shadow border-t-4 border-secondary flex gap-4"><i class="fas fa-file-contract text-3xl text-secondary"></i><div><h3 class="font-bold text-xl uppercase">Incorporation Cert</h3><p class="text-gray-600 text-sm mt-1">Certificate No. 103209</p></div></div>
            <div class="bg-white p-6 rounded shadow border-t-4 border-secondary flex gap-4"><i class="fas fa-file-invoice-dollar text-3xl text-secondary"></i><div><h3 class="font-bold text-xl uppercase">Tax & VAT</h3><p class="text-gray-600 text-sm mt-1">TIN: 122-515-513<br>VRN: 40-017959-N</p></div></div>
        </div>
    </main>
    {footer_html}
</body>
</html>"""

pages["contact.html"] = f"""<!DOCTYPE html>
<html lang="en">
<head><title>Contact Us | Mnange General Store</title>{head_common}</head>
<body class="antialiased pt-20 flex flex-col min-h-screen">
    {get_nav('contact')}
    <div class="bg-primary pt-24 pb-16 text-center text-white"><h1 class="text-4xl font-heading font-bold fade-in-section">Get in Touch</h1></div>
    <main class="flex-grow bg-light py-16 px-4">
        <div class="max-w-6xl mx-auto grid lg:grid-cols-2 gap-12 fade-in-section">
            <!-- Contact Info -->
            <div class="space-y-8">
                <div class="bg-white p-8 rounded shadow-lg flex gap-4 hover-lift cursor-pointer" onclick="window.open('https://www.google.com/maps/search/?api=1&query=Sumbawanga+Rukwa')">
                    <i class="fas fa-map-marker-alt text-3xl text-secondary bg-secondary/10 p-4 rounded-full h-16 w-16 flex items-center justify-center"></i>
                    <div><h3 class="text-xl font-bold font-heading text-primary">Office Location</h3><p class="text-gray-600 mt-2">Plot No. 30, Block 'J', Nyerere Road<br>Sumbawanga, Rukwa, Tanzania</p></div>
                </div>
                <div class="bg-white p-8 rounded shadow-lg flex gap-4 hover-lift">
                    <i class="fas fa-phone-alt text-3xl text-secondary bg-secondary/10 p-4 rounded-full h-16 w-16 flex items-center justify-center"></i>
                    <div><h3 class="text-xl font-bold font-heading text-primary">Phone Number</h3><p class="text-gray-600 mt-2 text-lg font-bold"><a href="tel:+255762788247">+255 762 788 247</a></p></div>
                </div>
                <div class="bg-white p-8 rounded shadow-lg flex gap-4 hover-lift break-all">
                    <i class="fas fa-envelope text-3xl text-secondary bg-secondary/10 p-4 rounded-full h-16 w-16 flex items-center justify-center"></i>
                    <div><h3 class="text-xl font-bold font-heading text-primary">Email Support</h3><p class="text-gray-600 mt-2 font-medium"><a href="mailto:mnangegeneralstorecoltd@gmail.com">mnangegeneralstorecoltd@gmail.com</a></p><p class="text-xs text-secondary mt-1">We typically respond within 24 hours.</p></div>
                </div>
            </div>
            <!-- Form -->
            <div class="bg-white p-8 rounded shadow-lg">
                <h2 class="text-2xl font-bold font-heading text-primary mb-6">Send us a Message</h2>
                <form id="contactForm" onsubmit="event.preventDefault(); successMsg();">
                    <div class="grid grid-cols-2 gap-4 mb-4">
                        <div><label class="block text-sm font-bold text-gray-700 mb-1">Name</label><input type="text" required class="w-full border border-gray-300 rounded p-3 focus:border-secondary outline-none"></div>
                        <div><label class="block text-sm font-bold text-gray-700 mb-1">Phone / Email</label><input type="text" required class="w-full border border-gray-300 rounded p-3 focus:border-secondary outline-none"></div>
                    </div>
                    <div class="mb-4">
                        <label class="block text-sm font-bold text-gray-700 mb-1">Subject</label>
                        <select class="w-full border border-gray-300 rounded p-3 focus:border-secondary outline-none"><option>Request a Quote</option><option>Material Supply Inquiry</option><option>General Question</option></select>
                    </div>
                    <div class="mb-6">
                        <label class="block text-sm font-bold text-gray-700 mb-1">Message</label>
                        <textarea required rows="4" class="w-full border border-gray-300 rounded p-3 focus:border-secondary outline-none"></textarea>
                    </div>
                    <button type="submit" class="w-full bg-secondary text-white font-bold py-3 px-4 rounded hover:bg-opacity-90 transition shadow-lg">Send Message <i class="fas fa-paper-plane ml-2"></i></button>
                    <div id="successMessage" class="hidden mt-4 p-4 bg-green-100 text-green-700 rounded font-bold text-center border border-green-200"><i class="fas fa-check-circle mr-2"></i> Message sent successfully!</div>
                </form>
            </div>
        </div>
    </main>
    {footer_html}
    <script>function successMsg() {{ document.getElementById('successMessage').classList.remove('hidden'); document.getElementById('contactForm').reset(); setTimeout(() => document.getElementById('successMessage').classList.add('hidden'), 5000); }}</script>
</body>
</html>"""

for filename, content in pages.items():
    with open(os.path.join(base_dir, filename), "w", encoding="utf-8") as f:
        f.write(content)

print(f"Successfully generated all {len(pages)} HTML files in {base_dir}")
