const fs = require('fs');
const path = require('path');

const baseDir = "C:\\Users\\user\\.gemini\\antigravity\\scratch\\mnange_website";
if (!fs.existsSync(baseDir)) {
    fs.mkdirSync(baseDir, { recursive: true });
}

const headCommon = `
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
        body { font-family: 'Inter', sans-serif; background-color: #fcfaf8; color: #334155; }
        h1, h2, h3, h4, h5, h6, .font-heading { font-family: 'Outfit', sans-serif; }
        .fade-in-section { opacity: 0; transform: translateY(30px); transition: opacity 0.8s ease-out, transform 0.8s ease-out; will-change: opacity, transform; }
        .fade-in-section.is-visible { opacity: 1; transform: none; }
        .hover-lift { transition: transform 0.3s ease, box-shadow 0.3s ease; }
        .hover-lift:hover { transform: translateY(-8px); box-shadow: 0 20px 25px -5px rgba(0,0,0,0.1); }
        .whatsapp-float { position: fixed; bottom: 30px; right: 30px; z-index: 100; transition: transform 0.3s; animation: float 3s ease-in-out infinite; }
        .whatsapp-float:hover { transform: scale(1.1); animation: none; }
        @keyframes float { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-10px); } }
    </style>
`;

function getNav(activePage) {
    const pages = ['index', 'about', 'services', 'projects', 'certifications', 'contact'];
    const names = { index: 'Home', about: 'About Us', services: 'Services', projects: 'Projects', certifications: 'Certifications', contact: 'Contact' };
    
    let links = '';
    pages.forEach(p => {
        let cls = (p === activePage) ? 'text-secondary' : 'text-gray-300 hover:text-secondary';
        links += `<a href="${p}.html" class="${cls} px-3 py-2 rounded-md font-medium transition-colors">${names[p]}</a>\n`;
    });

    return `
    <nav class="bg-primary/95 backdrop-blur-md fixed w-full top-0 z-50 text-white shadow-lg transition-all duration-300">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex items-center justify-between h-20">
                <a href="index.html" class="flex items-center gap-3">
                    <i class="fas fa-hard-hat text-secondary text-3xl"></i>
                    <div>
                        <h1 class="font-heading font-bold text-xl leading-none">Mnange General Store</h1>
                        <span class="text-xs text-gray-300 uppercase tracking-widest">Co. Ltd.</span>
                    </div>
                </a>
                <div class="hidden lg:block"><div class="flex items-center space-x-1">${links}<a href="contact.html" class="ml-4 bg-secondary text-white px-5 py-2 rounded-full font-bold shadow hover:bg-opacity-90">Get a Quote</a></div></div>
                <button id="mobile-menu-btn" class="lg:hidden p-2"><i class="fas fa-bars text-2xl"></i></button>
            </div>
        </div>
        <div class="lg:hidden fixed w-full bg-primary/95 shadow-xl transition-all duration-300 transform -translate-y-full opacity-0" id="mobile-menu" style="z-index:-1">
            <div class="px-4 py-8 space-y-4 text-center h-screen">
                ${links}<a href="contact.html" class="block mt-4 bg-secondary py-3 rounded-full font-bold text-white">Get a Quote</a>
            </div>
        </div>
    </nav>`;
}

const footerHtml = `
    <footer class="bg-dark text-gray-300 pt-16 pb-8 border-t-4 border-secondary mt-auto">
        <div class="max-w-7xl mx-auto px-4 grid md:grid-cols-4 gap-8 mb-8">
            <div class="space-y-4">
                <div class="flex items-center gap-3"><i class="fas fa-hard-hat text-secondary text-3xl"></i><div><h2 class="font-heading font-bold text-xl text-white">Mnange</h2><span class="text-xs">Gen. Store Co. Ltd</span></div></div>
                <p class="text-sm">Building Stronger Communities in Rukwa & Beyond.</p>
            </div>
            <div>
                <h3 class="font-heading font-bold text-lg text-white mb-4">Core Services</h3>
                <ul class="space-y-2 text-sm"><li><a href="services.html#civil" class="hover:text-secondary">Civil Engineering</a></li><li><a href="services.html#building" class="hover:text-secondary">Building Construction</a></li><li><a href="services.html#materials" class="hover:text-secondary">Materials Supply</a></li></ul>
            </div>
            <div>
                <h3 class="font-heading font-bold text-lg text-white mb-4">Quick Links</h3>
                <ul class="space-y-2 text-sm"><li><a href="projects.html" class="hover:text-secondary">Projects</a></li><li><a href="about.html" class="hover:text-secondary">About Us</a></li><li><a href="certifications.html" class="hover:text-secondary">Certifications</a></li></ul>
            </div>
            <div>
                <h3 class="font-heading font-bold text-lg text-white mb-4">Contact</h3>
                <ul class="space-y-3 text-sm">
                    <li><i class="fas fa-map-marker-alt text-secondary w-5"></i> Sumbawanga, Rukwa, Tanzania</li>
                    <li><i class="fas fa-phone-alt text-secondary w-5"></i> <a href="tel:+255762788247">+255 762 788 247</a></li>
                    <li><i class="fas fa-envelope text-secondary w-5"></i> <a href="mailto:mnangegeneralstorecoltd@gmail.com">mnangegeneralstorecoltd@<br/>gmail.com</a></li>
                </ul>
            </div>
        </div>
        <div class="max-w-7xl mx-auto px-4 border-t border-gray-800 pt-6 text-xs text-gray-500 text-center md:flex justify-between">
            <p>&copy; 2026 Mnange General Store Company Limited. All rights reserved.</p>
            <p>Designed by a Professional Tanzanian Web Designer</p>
        </div>
    </footer>
    <a href="https://wa.me/255762788247?text=Hello%20Mnange..." class="whatsapp-float bg-[#25D366] text-white rounded-full flex items-center justify-center w-14 h-14" target="_blank"><i class="fab fa-whatsapp text-3xl"></i></a>
    <button id="back-to-top" class="fixed bottom-32 right-8 bg-primary/80 opacity-0 invisible transition-all w-12 h-12 rounded-full text-white"><i class="fas fa-arrow-up"></i></button>
    <script>
        const btn = document.getElementById('mobile-menu-btn'), menu = document.getElementById('mobile-menu');
        if(btn) btn.addEventListener('click', () => { menu.classList.toggle('-translate-y-full'); menu.classList.toggle('opacity-0'); menu.style.zIndex = menu.style.zIndex==='-1'?'40':'-1'; });
        const obs = new IntersectionObserver(ents => ents.forEach(e => { if(e.isIntersecting){ e.target.classList.add('is-visible'); obs.unobserve(e.target); } }));
        document.querySelectorAll('.fade-in-section').forEach(el => obs.observe(el));
        window.addEventListener('scroll', () => { const b = document.getElementById('back-to-top'); if(window.scrollY>300) b.classList.remove('opacity-0','invisible'); else b.classList.add('opacity-0','invisible'); });
        document.getElementById('back-to-top').addEventListener('click', () => window.scrollTo({top:0, behavior:'smooth'}));
    </script>
`;

const pages = {};

pages["index.html"] = `<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head><title>Mnange General Store Co. Ltd | Home</title>${headCommon}</head>
<body class="antialiased pt-20 flex flex-col min-h-screen">
    ${getNav('index')}
    <main class="flex-grow">
        <section class="relative h-[85vh] flex items-center justify-center overflow-hidden">
            <img src="https://images.unsplash.com/photo-1541888081622-1b15c7e3a165?w=1600&auto=format&fit=crop" class="absolute inset-0 w-full h-full object-cover">
            <div class="absolute inset-0 bg-primary/60"></div>
            <div class="relative z-10 text-center px-4 fade-in-section">
                <span class="inline-block bg-secondary text-white px-4 py-1 rounded font-bold mb-4 tracking-wider text-sm">CRB CLASS 5 & 6 CONTRACTOR</span>
                <h1 class="text-5xl md:text-7xl font-heading font-extrabold text-white mb-6">Master-Level Engineering &<br><span class="text-secondary">Premium Materials</span></h1>
                <p class="text-xl text-gray-200 mb-8 font-light max-w-2xl mx-auto">Expert civil contractors and reliable building materials supplier for Rukwa and beyond since 1992.</p>
                <div class="flex flex-col sm:flex-row gap-4 justify-center">
                    <a href="contact.html" class="bg-secondary text-white px-8 py-4 rounded-full font-bold hover:bg-orange-600 shadow-xl transition-all hover:-translate-y-1"><i class="fas fa-clipboard-list mr-2"></i> Request a Quote</a>
                    <a href="projects.html" class="bg-transparent border-2 border-white text-white px-8 py-4 rounded-full font-bold hover:bg-white hover:text-primary transition-all"><i class="fas fa-hard-hat mr-2"></i> View Projects</a>
                </div>
            </div>
        </section>
        <section class="bg-white max-w-6xl mx-auto -mt-10 relative z-20 rounded-xl shadow-2xl py-10 grid grid-cols-2 md:grid-cols-4 px-4 text-center">
            <div><i class="fas fa-calendar-alt text-4xl text-secondary mb-2"></i><div class="text-4xl text-primary font-heading font-bold counter" data-target="34">0</div><div class="font-bold text-gray-500">Years Exp</div></div>
            <div><i class="fas fa-road text-4xl text-secondary mb-2"></i><div class="text-4xl text-primary font-heading font-bold counter" data-target="120">0</div><div class="font-bold text-gray-500">Projects</div></div>
            <div><i class="fas fa-users text-4xl text-secondary mb-2"></i><div class="text-4xl text-primary font-heading font-bold counter" data-target="150">0</div><div class="font-bold text-gray-500">Clients</div></div>
            <div><i class="fas fa-certificate text-4xl text-accent mb-2"></i><div class="text-4xl text-primary font-heading font-bold text-accent">5 & 6</div><div class="font-bold text-gray-500">CRB Class</div></div>
        </section>
        <!-- Testimonials -->
        <section class="py-24 bg-light px-4">
            <div class="max-w-6xl mx-auto fade-in-section text-center"><h2 class="text-4xl font-heading font-bold text-primary mb-12">Rukwa Trusts Us</h2>
                <div class="grid md:grid-cols-3 gap-8">
                    <div class="bg-white p-8 rounded shadow text-left border-t-4 border-secondary hover-lift"><i class="fas fa-quote-left text-3xl text-gray-200 mb-4 block"></i><p class="text-gray-600 mb-4 italic">"Perfect execution of Ulinji periodic maintenance despite heavy rains."</p><h4 class="font-bold text-primary">- Regional Engineer</h4></div>
                    <div class="bg-white p-8 rounded shadow text-left border-t-4 border-secondary hover-lift"><i class="fas fa-quote-left text-3xl text-gray-200 mb-4 block"></i><p class="text-gray-600 mb-4 italic">"They supply all our Y12 rebars and dangote cement. Delivery is flawless."</p><h4 class="font-bold text-primary">- Site Supervisor</h4></div>
                    <div class="bg-white p-8 rounded shadow text-left border-t-4 border-secondary hover-lift"><i class="fas fa-quote-left text-3xl text-gray-200 mb-4 block"></i><p class="text-gray-600 mb-4 italic">"Water tanks at Mpembano are stellar quality. Very professional team."</p><h4 class="font-bold text-primary">- Council Chairman</h4></div>
                </div>
            </div>
        </section>
    </main>
    ${footerHtml}
    <script>
        const observerC = new IntersectionObserver((es) => {
            if(es[0].isIntersecting) {
                document.querySelectorAll('.counter').forEach(el => {
                    let target = +el.getAttribute('data-target'), count = 0;
                    let iv = setInterval(() => { count += Math.ceil(target/20); if(count>=target){count=target;clearInterval(iv);} el.innerText = count+'+'; }, 40);
                });
                observerC.disconnect();
            }
        });
        const c = document.querySelector('.counter'); if(c) observerC.observe(c);
    </script>
</body>
</html>`;

pages["about.html"] = `<!DOCTYPE html>
<html lang="en">
<head><title>About Us | Mnange General Store</title>${headCommon}</head>
<body class="antialiased pt-20 flex flex-col min-h-screen">
    ${getNav('about')}
    <div class="bg-primary pt-24 pb-16 text-center text-white"><h1 class="text-4xl font-heading font-bold fade-in-section">Our Company Story</h1></div>
    <main class="flex-grow py-16 px-4 bg-light max-w-6xl mx-auto">
        <section class="grid lg:grid-cols-2 gap-12 items-center fade-in-section mb-20">
            <div>
                <h2 class="text-3xl font-heading font-bold text-primary mb-6">Built on Foundation of Trust</h2>
                <div class="space-y-4 text-gray-600 leading-relaxed text-lg">
                    <p>Established in 1992 as a modest hardware shop, Mnange General Store Company Limited has grown alongside Sumbawanga and the greater Rukwa region.</p>
                    <p>Understanding the severe infrastructure demands of our people, we registered as a civil contractor in 2017. Today, with CRB Class Five (Civil) and Class Six (Building) certification, we combine massive local building supply capabilities with master-level engineering execution.</p>
                </div>
            </div>
            <div><img src="https://images.unsplash.com/photo-1549424855-520e0ffb0cde?w=800&auto=format&fit=crop" class="rounded-xl shadow-lg w-full h-80 object-cover"></div>
        </section>
        <section class="fade-in-section">
            <h2 class="text-3xl font-heading font-bold text-primary text-center mb-10">Milestones of Excellence</h2>
            <div class="border-l-4 border-primary ml-4 space-y-8">
                <div class="relative pl-6"><div class="absolute w-4 h-4 bg-secondary rounded-full -left-2.5 top-1"></div><span class="bg-primary text-white text-xs px-2 py-1 rounded">1992</span><h3 class="font-bold text-xl mt-2 text-primary">Foundation</h3><p class="text-gray-600">Opened our hardware supply division in Sumbawanga.</p></div>
                <div class="relative pl-6"><div class="absolute w-4 h-4 bg-secondary rounded-full -left-2.5 top-1"></div><span class="bg-primary text-white text-xs px-2 py-1 rounded">2005</span><h3 class="font-bold text-xl mt-2 text-primary">Expansion</h3><p class="text-gray-600">Established main partnerships for wholesale cement & steel distribution.</p></div>
                <div class="relative pl-6"><div class="absolute w-4 h-4 bg-secondary rounded-full -left-2.5 top-1"></div><span class="bg-primary text-white text-xs px-2 py-1 rounded">2017</span><h3 class="font-bold text-xl mt-2 text-primary">Engineering Division</h3><p class="text-gray-600">Registered as CRB contractors to perform public civil works.</p></div>
                <div class="relative pl-6"><div class="absolute w-4 h-4 bg-secondary rounded-full -left-2.5 top-1"></div><span class="bg-primary text-white text-xs px-2 py-1 rounded">2022</span><h3 class="font-bold text-xl mt-2 text-primary">Class Upgrades</h3><p class="text-gray-600">Upgraded to CRB Class 5 & 6 status, executing 50+ government projects.</p></div>
            </div>
        </section>
    </main>
    ${footerHtml}
</body>
</html>`;

pages["services.html"] = `<!DOCTYPE html>
<html lang="en">
<head><title>Services | Mnange General Store</title>${headCommon}</head>
<body class="antialiased pt-20 flex flex-col min-h-screen">
    ${getNav('services')}
    <div class="bg-primary pt-24 pb-16 text-center text-white"><h1 class="text-4xl font-heading font-bold fade-in-section">Our Core Capabilities</h1></div>
    <main class="flex-grow py-16 px-4 bg-light max-w-4xl mx-auto space-y-6">
        <div class="bg-white rounded shadow-md fade-in-section overflow-hidden">
            <button class="w-full p-6 text-left font-bold text-2xl text-primary font-heading flex justify-between" onclick="this.nextElementSibling.classList.toggle('hidden');">Heavy Civil Engineering <i class="fas fa-chevron-down text-secondary pt-1"></i></button>
            <div class="p-6 border-t text-gray-600 bg-gray-50 leading-relaxed"><p class="mb-4 text-lg">As a Class 5 CRB contractor, we specialize in high-durability road networks and robust bridges.</p><ul class="grid grid-cols-2 gap-4"><li><i class="fas fa-check text-secondary mr-2"></i> Periodic Road Maintenance</li><li><i class="fas fa-check text-secondary mr-2"></i> Box Culvert Construction</li><li><i class="fas fa-check text-secondary mr-2"></i> Spot & Emergency Improvements</li><li><i class="fas fa-check text-secondary mr-2"></i> Drainage Implementation</li></ul></div>
        </div>
        <div class="bg-white rounded shadow-md fade-in-section overflow-hidden">
            <button class="w-full p-6 text-left font-bold text-2xl text-primary font-heading flex justify-between" onclick="this.nextElementSibling.classList.toggle('hidden');">Building Construction <i class="fas fa-chevron-down text-secondary pt-1"></i></button>
            <div class="p-6 border-t text-gray-600 hidden bg-gray-50 leading-relaxed"><p class="mb-4 text-lg">Class B6 vertical building contractor ensuring architectural visions are met with uncompromised integrity.</p><ul class="grid grid-cols-2 gap-4"><li><i class="fas fa-check text-secondary mr-2"></i> Commercial Complexes</li><li><i class="fas fa-check text-secondary mr-2"></i> Structural Foundations</li><li><i class="fas fa-check text-secondary mr-2"></i> Health & School Institutions</li><li><i class="fas fa-check text-secondary mr-2"></i> Concrete Works</li></ul></div>
        </div>
        <div class="bg-white rounded shadow-md fade-in-section overflow-hidden">
            <button class="w-full p-6 text-left font-bold text-2xl text-primary font-heading flex justify-between" onclick="this.nextElementSibling.classList.toggle('hidden');">Water Supply Systems <i class="fas fa-chevron-down text-secondary pt-1"></i></button>
            <div class="p-6 border-t text-gray-600 hidden bg-gray-50 leading-relaxed"><p class="mb-4 text-lg">We build community water infrastructure designed to last generations.</p><ul class="grid grid-cols-2 gap-4"><li><i class="fas fa-check text-secondary mr-2"></i> 50k+ Litre Storage Tanks</li><li><i class="fas fa-check text-secondary mr-2"></i> HDPE Pipeline Trenching</li><li><i class="fas fa-check text-secondary mr-2"></i> Pump Installations</li><li><i class="fas fa-check text-secondary mr-2"></i> Community Distribution Points</li></ul></div>
        </div>
        <div class="bg-white rounded shadow-md fade-in-section overflow-hidden border-l-4 border-secondary">
            <button class="w-full p-6 text-left font-bold text-2xl text-primary font-heading flex justify-between" onclick="this.nextElementSibling.classList.toggle('hidden');">Material & Hardware Store <i class="fas fa-chevron-down text-secondary pt-1"></i></button>
            <div class="p-6 border-t text-gray-600 bg-gray-50 leading-relaxed"><p class="mb-4 text-lg border-b border-gray-200 pb-4">Our massive inventory makes us the "One-Stop Solution" for fellow contractors.</p>
                <div class="grid grid-cols-2 md:grid-cols-3 gap-6">
                    <div><h4 class="font-bold text-dark mb-2">Structural</h4><ul class="text-sm space-y-1"><li>Premium Cement</li><li>Reinforcement Bars</li><li>Binding Wire</li></ul></div>
                    <div><h4 class="font-bold text-dark mb-2">Plumbing & Electrics</h4><ul class="text-sm space-y-1"><li>PVC & PPR Pipes</li><li>Water Tanks</li><li>Cables & Breakers</li></ul></div>
                    <div><h4 class="font-bold text-dark mb-2">Finishing</h4><ul class="text-sm space-y-1"><li>Paints & Coatings</li><li>Roofing Sheets</li><li>Gypsum</li></ul></div>
                </div>
            </div>
        </div>
    </main>
    ${footerHtml}
</body>
</html>`;

pages["projects.html"] = `<!DOCTYPE html>
<html lang="en">
<head><title>Projects | Mnange General Store</title>${headCommon}</head>
<body class="antialiased pt-20 flex flex-col min-h-screen">
    ${getNav('projects')}
    <div class="bg-primary pt-24 pb-16 text-center text-white"><h1 class="text-4xl font-heading font-bold fade-in-section">Featured Project Portfolio</h1></div>
    <main class="flex-grow bg-light py-12">
        <div class="max-w-6xl mx-auto px-4 mb-8 text-center fade-in-section">
            <button class="f-btn bg-secondary text-white px-6 py-2 rounded-full font-bold shadow active mx-1" onclick="filter('all', this)">All</button>
            <button class="f-btn bg-gray-200 text-gray-700 hover:bg-gray-300 px-6 py-2 rounded-full font-bold mx-1" onclick="filter('civil', this)">Civil</button>
            <button class="f-btn bg-gray-200 text-gray-700 hover:bg-gray-300 px-6 py-2 rounded-full font-bold mx-1" onclick="filter('water', this)">Water Supply</button>
        </div>
        <div class="max-w-6xl mx-auto px-4 grid md:grid-cols-3 gap-8" id="grid">
            <div class="proj civil bg-white rounded-xl shadow-lg border border-gray-100 overflow-hidden hover-lift" onclick="mod('Ulinji–Mawenzusi Roads','Periodic spot maintenance and box culverts', 'https://images.unsplash.com/photo-1541888081622-1b15c7e3a165?w=800')">
                <img src="https://images.unsplash.com/photo-1541888081622-1b15c7e3a165?w=500&auto=format&fit=crop" class="w-full h-48 object-cover"><div class="p-5"><p class="text-secondary font-bold text-xs mb-1 uppercase">Civil Works</p><h3 class="font-bold text-xl text-primary">Ulinji–Mawenzusi Roads</h3></div></div>
            <div class="proj civil bg-white rounded-xl shadow-lg border border-gray-100 overflow-hidden hover-lift" onclick="mod('Kaengesa–Sandulula Road','17km periodic maintenance', 'https://images.unsplash.com/photo-1503387762-592deb58ef4e?w=800')">
                <img src="https://images.unsplash.com/photo-1503387762-592deb58ef4e?w=500&auto=format&fit=crop" class="w-full h-48 object-cover"><div class="p-5"><p class="text-secondary font-bold text-xs mb-1 uppercase">Civil Works</p><h3 class="font-bold text-xl text-primary">Kaengesa–Sandulula Road</h3></div></div>
            <div class="proj water bg-white rounded-xl shadow-lg border border-gray-100 overflow-hidden hover-lift" onclick="mod('Mpembano Water Supply','Tanks, Points & Pipelines for municipal network', 'https://images.unsplash.com/photo-1584988775463-bd0de5bc6fba?w=800')">
                <img src="https://images.unsplash.com/photo-1584988775463-bd0de5bc6fba?w=500&auto=format&fit=crop" class="w-full h-48 object-cover"><div class="p-5"><p class="text-blue-500 font-bold text-xs mb-1 uppercase">Water Supply</p><h3 class="font-bold text-xl text-primary">Mpembano Water Supply</h3></div></div>
            <div class="proj civil bg-white rounded-xl shadow-lg border border-gray-100 overflow-hidden hover-lift" onclick="mod('Mtowisa–Santaukia','Emergency road rehabilitation wash-out fix', 'https://images.unsplash.com/photo-1549424855-520e0ffb0cde?w=800')">
                <img src="https://images.unsplash.com/photo-1549424855-520e0ffb0cde?w=500&auto=format&fit=crop" class="w-full h-48 object-cover"><div class="p-5"><p class="text-secondary font-bold text-xs mb-1 uppercase">Civil Works</p><h3 class="font-bold text-xl text-primary">Mtowisa–Santaukia</h3></div></div>
            <div class="proj civil bg-white rounded-xl shadow-lg border border-gray-100 overflow-hidden hover-lift" onclick="mod('Inyonga Bridge','Major bridge structural repair', 'https://images.unsplash.com/photo-1594913210419-74d445bd033d?w=800')">
                <img src="https://images.unsplash.com/photo-1594913210419-74d445bd033d?w=500&auto=format&fit=crop" class="w-full h-48 object-cover"><div class="p-5"><p class="text-secondary font-bold text-xs mb-1 uppercase">Bridge Works</p><h3 class="font-bold text-xl text-primary">Inyonga Bridge</h3></div></div>
            <div class="proj civil bg-white rounded-xl shadow-lg border border-gray-100 overflow-hidden hover-lift" onclick="mod('Miangalua–Chombe','5km spot improvement', 'https://images.unsplash.com/photo-1532054907954-47702677ce09?w=800')">
                <img src="https://images.unsplash.com/photo-1532054907954-47702677ce09?w=500&auto=format&fit=crop" class="w-full h-48 object-cover"><div class="p-5"><p class="text-secondary font-bold text-xs mb-1 uppercase">Civil Works</p><h3 class="font-bold text-xl text-primary">Miangalua–Chombe</h3></div></div>
        </div>
    </main>
    <!-- Modal -->
    <div id="m" class="fixed inset-0 bg-black/80 z-[100] hidden items-center justify-center p-4">
        <div class="bg-white rounded-xl max-w-2xl w-full p-6 relative">
            <button onclick="document.getElementById('m').classList.replace('flex','hidden')" class="absolute top-4 right-4 bg-gray-200 w-8 h-8 rounded-full font-bold hover:bg-gray-300">X</button>
            <h2 id="m-t" class="text-2xl font-bold font-heading text-primary mb-2"></h2>
            <p id="m-d" class="text-gray-600 mb-4"></p>
            <img id="m-i" class="w-full h-64 object-cover rounded-lg mb-4">
            <a href="contact.html" class="bg-secondary text-white px-6 py-2 rounded font-bold block text-center">Request Quote for similar</a>
        </div>
    </div>
    ${footerHtml}
    <script>
        function filter(c, t) {
            document.querySelectorAll('.f-btn').forEach(b => {b.classList.remove('bg-secondary','text-white','shadow'); b.classList.add('bg-gray-200','text-gray-700');});
            t.classList.add('bg-secondary','text-white','shadow'); t.classList.remove('bg-gray-200','text-gray-700');
            document.querySelectorAll('.proj').forEach(p => p.style.display = (c==='all'||p.classList.contains(c))?'block':'none');
        }
        function mod(t, d, img){ document.getElementById('m-t').innerText=t; document.getElementById('m-d').innerText=d; document.getElementById('m-i').src=img; document.getElementById('m').classList.replace('hidden','flex'); }
    </script>
</body>
</html>`;

pages["certifications.html"] = `<!DOCTYPE html>
<html lang="en">
<head><title>Certifications | Mnange General Store</title>${headCommon}</head>
<body class="antialiased pt-20 flex flex-col min-h-screen">
    ${getNav('certifications')}
    <div class="bg-primary pt-24 pb-16 text-center text-white"><h1 class="text-4xl font-heading font-bold fade-in-section">Verified Credentials</h1></div>
    <main class="flex-grow bg-light py-16 px-4">
        <div class="max-w-4xl mx-auto grid md:grid-cols-2 gap-8 fade-in-section">
            <div class="bg-white p-8 rounded-xl shadow border-t-4 border-accent hover-lift flex gap-4"><i class="fas fa-certificate text-3xl text-accent"></i><div><h3 class="font-bold text-lg uppercase mb-1">CRB Civil Contractor</h3><p class="text-gray-600 font-mono bg-gray-100 px-2 py-1 inline-block rounded text-sm mt-2">Class Five: C5/1343/10/2022</p></div></div>
            <div class="bg-white p-8 rounded-xl shadow border-t-4 border-accent hover-lift flex gap-4"><i class="fas fa-building text-3xl text-accent"></i><div><h3 class="font-bold text-lg uppercase mb-1">CRB Building Contractor</h3><p class="text-gray-600 font-mono bg-gray-100 px-2 py-1 inline-block rounded text-sm mt-2">Class Six: B6/1100/03/2017</p></div></div>
            <div class="bg-white p-8 rounded-xl shadow border-t-4 border-secondary hover-lift flex gap-4"><i class="fas fa-file-contract text-3xl text-secondary"></i><div><h3 class="font-bold text-lg uppercase mb-1">Business Licenses</h3><p class="text-gray-600 text-sm mt-1">Civil Works, Hardware & Building Supply Verified</p></div></div>
            <div class="bg-white p-8 rounded-xl shadow border-t-4 border-secondary hover-lift flex gap-4"><i class="fas fa-file-invoice-dollar text-3xl text-secondary"></i><div><h3 class="font-bold text-lg uppercase mb-1">Tax & VAT Verified</h3><p class="text-gray-600 font-mono text-sm mt-2">TIN: 122-515-513<br>VRN: 40-017959-N</p></div></div>
        </div>
    </main>
    ${footerHtml}
</body>
</html>`;

pages["contact.html"] = `<!DOCTYPE html>
<html lang="en">
<head><title>Contact Us | Mnange General Store</title>${headCommon}</head>
<body class="antialiased pt-20 flex flex-col min-h-screen">
    ${getNav('contact')}
    <div class="bg-primary pt-24 pb-16 text-center text-white"><h1 class="text-4xl font-heading font-bold fade-in-section">Get In Touch</h1></div>
    <main class="flex-grow bg-light py-16 px-4">
        <div class="max-w-6xl mx-auto grid lg:grid-cols-2 gap-12 fade-in-section">
            <div class="space-y-6">
                <div class="bg-white p-8 rounded border border-gray-100 shadow flex gap-4"><div class="w-16 h-16 rounded-full bg-secondary/10 flex items-center justify-center shrink-0"><i class="fas fa-map-marker-alt text-2xl text-secondary"></i></div><div><h3 class="font-bold font-heading text-xl text-primary">Visit Our Office</h3><p class="text-gray-600 mt-2">Plot No. 30, Block 'J', Nyerere Road<br>Sumbawanga, Rukwa, Tanzania</p></div></div>
                <div class="bg-white p-8 rounded border border-gray-100 shadow flex gap-4"><div class="w-16 h-16 rounded-full bg-secondary/10 flex items-center justify-center shrink-0"><i class="fas fa-phone-alt text-2xl text-secondary"></i></div><div><h3 class="font-bold font-heading text-xl text-primary">Call Us directly</h3><p class="text-gray-600 mt-2 font-bold text-lg"><a href="tel:+255762788247">+255 762 788 247</a></p></div></div>
                <div class="bg-white p-8 rounded border border-gray-100 shadow flex gap-4"><div class="w-16 h-16 rounded-full bg-secondary/10 flex items-center justify-center shrink-0"><i class="fas fa-envelope text-2xl text-secondary"></i></div><div><h3 class="font-bold font-heading text-xl text-primary">Send an Email</h3><p class="text-gray-600 mt-2 font-medium break-all"><a href="mailto:mnangegeneralstorecoltd@gmail.com">mnangegeneralstorecoltd@gmail.com</a></p></div></div>
            </div>
            <div class="bg-white p-8 rounded shadow-lg border-t-8 border-primary">
                <h2 class="text-2xl font-bold font-heading text-primary mb-6">Request Evaluation</h2>
                <form id="cf" onsubmit="event.preventDefault(); document.getElementById('msg').classList.remove('hidden'); this.reset(); setTimeout(()=>document.getElementById('msg').classList.add('hidden'),4000);">
                    <div class="grid grid-cols-2 gap-4 mb-4"><div><label class="block font-bold text-sm text-gray-700 mb-1">Name</label><input type="text" required class="w-full border p-3 rounded"></div><div><label class="block font-bold text-sm text-gray-700 mb-1">Phone</label><input type="text" required class="w-full border p-3 rounded"></div></div>
                    <div class="mb-4"><label class="block font-bold text-sm text-gray-700 mb-1">Subject</label><select class="w-full border p-3 rounded"><option>Material Quote</option><option>Civil Work Inquiry</option></select></div>
                    <div class="mb-6"><label class="block font-bold text-sm text-gray-700 mb-1">Message</label><textarea required rows="4" class="w-full border p-3 rounded"></textarea></div>
                    <button type="submit" class="w-full bg-secondary text-white font-bold py-4 rounded hover:bg-opacity-90 shadow-lg">Send Message <i class="fas fa-paper-plane ml-2"></i></button>
                    <div id="msg" class="hidden bg-green-100 text-green-800 p-4 mt-4 rounded text-center font-bold"><i class="fas fa-check-circle mr-2"></i> Message Sent Successfully!</div>
                </form>
            </div>
        </div>
    </main>
    ${footerHtml}
</body>
</html>`;

for (let [f, c] of Object.entries(pages)) {
    fs.writeFileSync(path.join(baseDir, f), c);
}
console.log('All 6 files Generated.');
