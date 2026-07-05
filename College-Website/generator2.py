import os

base_dir = r"c:\PYTHON_TRAINING\FSD\College-Website\pages"
about_path = os.path.join(base_dir, "about.html")

with open(about_path, "r", encoding="utf-8") as f:
    content = f.read()

main_start = content.find('<main id="main-content" style="padding-top: 80px;">')
main_end = content.find('</main>') + len('</main>')

header_html = content[:main_start]
footer_html = content[main_end:]

pages = {
    "placements.html": """<main id="main-content" style="padding-top: 80px;">
        <section class="page-header bg-secondary">
            <div class="container text-center fade-in">
                <h1 class="section-title">Placements</h1>
                <p class="section-subtitle">Our track record speaks for itself.</p>
            </div>
        </section>
        <section class="section">
            <div class="container text-center fade-in">
                <h2>Top Recruiters</h2>
                <div style="display: flex; gap: 30px; justify-content: center; margin-top: 40px; flex-wrap: wrap;">
                    <div class="glass-panel" style="padding: 20px 40px; border-radius: 8px; font-weight: bold; font-size: 1.2rem;">Tech Corp</div>
                    <div class="glass-panel" style="padding: 20px 40px; border-radius: 8px; font-weight: bold; font-size: 1.2rem;">Global Systems</div>
                    <div class="glass-panel" style="padding: 20px 40px; border-radius: 8px; font-weight: bold; font-size: 1.2rem;">Innovate AI</div>
                    <div class="glass-panel" style="padding: 20px 40px; border-radius: 8px; font-weight: bold; font-size: 1.2rem;">Future Networks</div>
                </div>
            </div>
        </section>
    </main>""",
    
    "events.html": """<main id="main-content" style="padding-top: 80px;">
        <section class="page-header bg-secondary">
            <div class="container text-center fade-in">
                <h1 class="section-title">Campus Events</h1>
                <p class="section-subtitle">Discover upcoming and past events at MITS.</p>
            </div>
        </section>
        <section class="section">
            <div class="container text-center fade-in">
                <div class="glass-panel" style="padding: 40px; border-radius: 12px; margin-bottom: 20px;">
                    <h3>Tech Symposium 2026</h3>
                    <p style="color: var(--text-secondary); margin-bottom: 20px;">Join us for an exciting 3-day tech event featuring coding challenges, hackathons, and guest lectures from industry veterans.</p>
                    <button class="btn btn-primary">Register Now</button>
                </div>
                <div class="glass-panel" style="padding: 40px; border-radius: 12px;">
                    <h3>Cultural Fest 'Aura'</h3>
                    <p style="color: var(--text-secondary); margin-bottom: 20px;">Experience the vibrant culture of MITS through music, dance, and arts.</p>
                    <button class="btn btn-primary">View Details</button>
                </div>
            </div>
        </section>
    </main>"""
}

import re

for filename, main_content in pages.items():
    page_name = filename.split('.')[0].capitalize()
    mod_header = re.sub(r'<title>.*?</title>', f'<title>{page_name} | MITS</title>', header_html)
    mod_header = mod_header.replace('class="nav-link active">About', 'class="nav-link">About')
    pattern = f'href="{filename}" class="nav-link"'
    mod_header = mod_header.replace(pattern, f'href="{filename}" class="nav-link active"')
    
    full_html = mod_header + main_content + footer_html
    
    filepath = os.path.join(base_dir, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Created {filename}")
