import os

# Base paths
base_dir = r"c:\PYTHON_TRAINING\FSD\College-Website\pages"
about_path = os.path.join(base_dir, "about.html")

# Read about.html to extract boilerplate
with open(about_path, "r", encoding="utf-8") as f:
    content = f.read()

# Split around <main id="main-content" style="padding-top: 80px;"> ... </main>
main_start = content.find('<main id="main-content" style="padding-top: 80px;">')
main_end = content.find('</main>') + len('</main>')

header_html = content[:main_start]
footer_html = content[main_end:]

pages = {
    "departments.html": """<main id="main-content" style="padding-top: 80px;">
        <section class="page-header bg-secondary">
            <div class="container text-center fade-in">
                <h1 class="section-title">Our Departments</h1>
                <p class="section-subtitle">Explore the diverse academic disciplines at MITS.</p>
            </div>
        </section>
        <section class="section">
            <div class="container">
                <div class="features-grid">
                    <div class="feature-card glass-panel fade-in">
                        <div class="feature-icon"><i data-lucide="monitor"></i></div>
                        <h3>Computer Science</h3>
                        <p>Focuses on computing, AI, and software engineering.</p>
                    </div>
                    <div class="feature-card glass-panel fade-in">
                        <div class="feature-icon"><i data-lucide="cpu"></i></div>
                        <h3>Electronics & Comm.</h3>
                        <p>Core electronics, VLSI, and communication networks.</p>
                    </div>
                    <div class="feature-card glass-panel fade-in">
                        <div class="feature-icon"><i data-lucide="settings"></i></div>
                        <h3>Mechanical</h3>
                        <p>Robotics, thermodynamics, and manufacturing.</p>
                    </div>
                    <div class="feature-card glass-panel fade-in">
                        <div class="feature-icon"><i data-lucide="building"></i></div>
                        <h3>Civil</h3>
                        <p>Structural engineering, architecture, and planning.</p>
                    </div>
                </div>
            </div>
        </section>
    </main>""",

    "courses.html": """<main id="main-content" style="padding-top: 80px;">
        <section class="page-header bg-secondary">
            <div class="container text-center fade-in">
                <h1 class="section-title">Courses Offered</h1>
                <p class="section-subtitle">Undergraduate and Postgraduate programs tailored for the future.</p>
            </div>
        </section>
        <section class="section">
            <div class="container">
                <div class="about-grid">
                    <div class="glass-panel p-4 fade-in" style="padding: 30px; border-radius: 12px;">
                        <h2>Undergraduate (B.Tech)</h2>
                        <ul style="list-style: disc; margin-left: 20px; line-height: 2;">
                            <li>Computer Science and Engineering (CSE)</li>
                            <li>CSE (Artificial Intelligence & Machine Learning)</li>
                            <li>CSE (Data Science)</li>
                            <li>Electronics & Communication Engineering (ECE)</li>
                            <li>Mechanical Engineering (ME)</li>
                        </ul>
                    </div>
                    <div class="glass-panel p-4 fade-in" style="padding: 30px; border-radius: 12px;">
                        <h2>Postgraduate (M.Tech, MBA, MCA)</h2>
                        <ul style="list-style: disc; margin-left: 20px; line-height: 2;">
                            <li>M.Tech - Advanced Computer Science</li>
                            <li>M.Tech - VLSI Design</li>
                            <li>Master of Business Administration (MBA)</li>
                            <li>Master of Computer Applications (MCA)</li>
                        </ul>
                    </div>
                </div>
            </div>
        </section>
    </main>""",

    "admissions.html": """<main id="main-content" style="padding-top: 80px;">
        <section class="page-header bg-secondary">
            <div class="container text-center fade-in">
                <h1 class="section-title">Admissions</h1>
                <p class="section-subtitle">Join the MITS family. Learn about our admission process.</p>
            </div>
        </section>
        <section class="section">
            <div class="container text-center fade-in">
                <h2>Admission Process 2026</h2>
                <p style="max-width: 600px; margin: 20px auto; line-height: 1.8;">Admissions to B.Tech are based on the state-level entrance examination (EAMCET) rank. Management quota seats are available based on merit. Please contact the admission cell for details.</p>
                <button class="btn btn-primary" style="margin-top: 20px;">Download Brochure</button>
            </div>
        </section>
    </main>""",

    "faculty.html": """<main id="main-content" style="padding-top: 80px;">
        <section class="page-header bg-secondary">
            <div class="container text-center fade-in">
                <h1 class="section-title">Our Faculty</h1>
                <p class="section-subtitle">Learn from industry experts and renowned researchers.</p>
            </div>
        </section>
        <section class="section">
            <div class="container">
                <div class="features-grid">
                    <div class="feature-card glass-panel fade-in">
                        <img src="https://images.unsplash.com/photo-1568602471122-7832951cc4c5?ixlib=rb-4.0.3&auto=format&fit=crop&w=300&q=80" style="width: 100px; height: 100px; border-radius: 50%; object-fit: cover; margin-bottom: 15px;">
                        <h3>Dr. Ramesh Kumar</h3>
                        <p>HOD, Computer Science</p>
                    </div>
                    <div class="feature-card glass-panel fade-in">
                        <img src="https://images.unsplash.com/photo-1580489944761-15a19d654956?ixlib=rb-4.0.3&auto=format&fit=crop&w=300&q=80" style="width: 100px; height: 100px; border-radius: 50%; object-fit: cover; margin-bottom: 15px;">
                        <h3>Dr. Sunitha Reddy</h3>
                        <p>Professor, AI & ML</p>
                    </div>
                    <div class="feature-card glass-panel fade-in">
                        <img src="https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?ixlib=rb-4.0.3&auto=format&fit=crop&w=300&q=80" style="width: 100px; height: 100px; border-radius: 50%; object-fit: cover; margin-bottom: 15px;">
                        <h3>Prof. Anand Rao</h3>
                        <p>Associate Prof, ECE</p>
                    </div>
                    <div class="feature-card glass-panel fade-in">
                        <img src="https://images.unsplash.com/photo-1544005313-94ddf0286df2?ixlib=rb-4.0.3&auto=format&fit=crop&w=300&q=80" style="width: 100px; height: 100px; border-radius: 50%; object-fit: cover; margin-bottom: 15px;">
                        <h3>Dr. Kavitha M.</h3>
                        <p>HOD, MBA</p>
                    </div>
                </div>
            </div>
        </section>
    </main>""",

    "gallery.html": """<main id="main-content" style="padding-top: 80px;">
        <section class="page-header bg-secondary">
            <div class="container text-center fade-in">
                <h1 class="section-title">Campus Gallery</h1>
                <p class="section-subtitle">Experience the vibrant life at MITS campus.</p>
            </div>
        </section>
        <section class="section">
            <div class="container">
                <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px;">
                    <img src="https://images.unsplash.com/photo-1541339907198-e08756dedf3f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80" class="fade-in" style="width: 100%; height: 250px; object-fit: cover; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
                    <img src="https://images.unsplash.com/photo-1523050854058-8df90110c9f1?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80" class="fade-in" style="width: 100%; height: 250px; object-fit: cover; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
                    <img src="https://images.unsplash.com/photo-1562774053-701939374585?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80" class="fade-in" style="width: 100%; height: 250px; object-fit: cover; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
                    <img src="https://images.unsplash.com/photo-1571260899304-4250708ec6e5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80" class="fade-in" style="width: 100%; height: 250px; object-fit: cover; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
                    <img src="https://images.unsplash.com/photo-1525926477800-7a3b10316ac6?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80" class="fade-in" style="width: 100%; height: 250px; object-fit: cover; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
                    <img src="https://images.unsplash.com/photo-1606761568499-6d2451b23c66?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80" class="fade-in" style="width: 100%; height: 250px; object-fit: cover; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
                </div>
            </div>
        </section>
    </main>""",

    "contact.html": """<main id="main-content" style="padding-top: 80px;">
        <section class="page-header bg-secondary">
            <div class="container text-center fade-in">
                <h1 class="section-title">Contact Us</h1>
                <p class="section-subtitle">We would love to hear from you. Drop us a message!</p>
            </div>
        </section>
        <section class="section">
            <div class="container">
                <div class="about-grid">
                    <div class="glass-panel p-4 fade-in" style="padding: 30px; border-radius: 12px;">
                        <h2>Get in Touch</h2>
                        <form style="display: flex; flex-direction: column; gap: 15px; margin-top: 20px;">
                            <input type="text" placeholder="Your Name" style="padding: 12px; border-radius: 8px; border: 1px solid var(--border-color); background: var(--bg-main); color: var(--text-primary); outline: none;">
                            <input type="email" placeholder="Your Email" style="padding: 12px; border-radius: 8px; border: 1px solid var(--border-color); background: var(--bg-main); color: var(--text-primary); outline: none;">
                            <textarea placeholder="Your Message" rows="5" style="padding: 12px; border-radius: 8px; border: 1px solid var(--border-color); background: var(--bg-main); color: var(--text-primary); outline: none;"></textarea>
                            <button type="button" class="btn btn-primary" onclick="showToast('Message sent successfully!')">Send Message</button>
                        </form>
                    </div>
                    <div class="glass-panel p-4 fade-in" style="padding: 30px; border-radius: 12px;">
                        <h2>Location</h2>
                        <ul class="footer-contact" style="list-style: none; padding: 0; margin-top: 20px; line-height: 2;">
                            <li style="display: flex; align-items: center; gap: 10px;"><i data-lucide="map-pin" style="color: var(--primary-color);"></i> 123 Education Blvd, Tech City, ST 12345</li>
                            <li style="display: flex; align-items: center; gap: 10px;"><i data-lucide="phone" style="color: var(--primary-color);"></i> +1 (555) 123-4567</li>
                            <li style="display: flex; align-items: center; gap: 10px;"><i data-lucide="mail" style="color: var(--primary-color);"></i> admissions@mits.edu</li>
                        </ul>
                        <div style="margin-top: 20px; height: 200px; background-color: var(--border-color); border-radius: 8px; display: flex; align-items: center; justify-content: center;">
                            <span style="color: var(--text-secondary);">[ Google Maps Embed Placeholder ]</span>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    </main>"""
}

# Update active nav links in header specifically for each page
import re

for filename, main_content in pages.items():
    page_name = filename.split('.')[0].capitalize()
    
    # Custom title
    mod_header = re.sub(r'<title>.*?</title>', f'<title>{page_name} | MITS</title>', header_html)
    
    # Fix active link: remove active from About, add to current page
    mod_header = mod_header.replace('class="nav-link active">About', 'class="nav-link">About')
    # Use regex to add active class to the current page link
    pattern = f'href="{filename}" class="nav-link"'
    mod_header = mod_header.replace(pattern, f'href="{filename}" class="nav-link active"')
    
    # For submenus (Departments, Courses) they don't have .nav-link on their <li><a> but on the parent. 
    # Just basic highlighting is fine.
    
    full_html = mod_header + main_content + footer_html
    
    filepath = os.path.join(base_dir, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Created {filename}")
