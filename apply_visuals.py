import os
import glob

html_files = glob.glob("*.html")

nav_svg = """<a href="index.html" class="nav-logo">
  <svg class="nav-logo-icon" viewBox="0 0 64 80" width="34" height="42" xmlns="http://www.w3.org/2000/svg">
    <g stroke="var(--c-gold)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
      <rect x="10" y="10" width="44" height="60" fill="none" />
      <line x1="10" y1="10" x2="32" y2="24" />
      <line x1="54" y1="10" x2="32" y2="24" />
      <line x1="10" y1="70" x2="32" y2="56" />
      <line x1="54" y1="70" x2="32" y2="56" />
      <line x1="32" y1="24" x2="32" y2="56" />
    </g>
    <line x1="6" y1="74" x2="40" y2="40" stroke="var(--c-gold)" stroke-width="8" stroke-linecap="square" />
    <polygon points="52,28 34,34 46,46" fill="var(--c-gold)" />
  </svg>
  <span class="nav-logo-wordmark">Exit Ready<span class="nav-logo-ai">AI</span></span>
</a>"""

for file in html_files:
    with open(file, 'r') as f:
        content = f.read()
    
    # Replace the nav image link
    import re
    content = re.sub(r'<a href="index.html" class="logo-link">\s*<img src="assets/images/logo-primary.png".*?</a>', nav_svg, content, flags=re.DOTALL)
    
    with open(file, 'w') as f:
        f.write(content)

with open('styles.css', 'r') as f:
    css = f.read()

new_css = """
/* Nav Logo */
.nav-logo {
  display: inline-flex;
  align-items: center;
  gap: 0.75rem;
  text-decoration: none;
}
.nav-logo-icon {
  flex-shrink: 0;
}
.nav-logo-wordmark {
  font-family: var(--f-heading);
  font-weight: 700;
  font-size: 2rem;
  color: var(--c-navy);
  letter-spacing: -0.02em;
}
.nav-logo-ai {
  font-family: var(--f-heading);
  font-weight: 700;
  color: var(--c-gold);
  font-size: 1.15rem;
  margin-left: 0.15rem;
  vertical-align: super;
  line-height: 0;
}

.hero-section {
  background-color: var(--c-navy);
  background-image: linear-gradient(rgba(26, 37, 64, 0.85), rgba(26, 37, 64, 0.95)), url('assets/images/midwest_aerial.png');
  background-size: cover;
  background-position: center;
}
"""

if "/* Nav Logo */" not in css:
    css += new_css
else:
    css = css.replace("url('assets/images/midwest_aerial.webp')", "url('assets/images/midwest_aerial.png')")

with open('styles.css', 'w') as f:
    f.write(css)

with open('index.html', 'r') as f:
    c = f.read()

target1 = '<section class="section section-navy">'
replace1 = '<section class="section section-navy" style="position: relative; overflow: hidden;">\n      <img src="assets/images/premium_abstract.png" alt="" style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; object-fit: cover; opacity: 0.4; mix-blend-mode: color-dodge; pointer-events: none;">'
if target1 in c:
    c = c.replace(target1, replace1)

target2 = '<div class="container">\n        <div class="stats-grid">'
replace2 = '<div class="container" style="position: relative; z-index: 1;">\n        <div class="stats-grid">'
if target2 in c:
    c = c.replace(target2, replace2)

with open('index.html', 'w') as f:
    f.write(c)

print("Visuals integration completed successfully!")
