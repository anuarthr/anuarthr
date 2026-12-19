"""Genera las filas de iconos del README (assets/*.svg).

Iconos de skillicons.dev (MIT, github.com/tandpfun/skill-icons) y, para lo que no tiene,
un mosaico con la misma forma y el logo de Simple Icons (CC0, simpleicons.org) o un dibujo propio.
Cada icono lleva su nombre debajo. Uso: python -I scripts/stack_icons.py (necesita red).
"""
import re
import sys
import urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'assets'
BG = '#242938'          # fondo de los mosaicos oscuros de skillicons
LABEL = '#8b949e'       # gris legible en el tema claro y en el oscuro de GitHub
CELL, TILE, H = 92, 48, 70
FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"

ROWS = {
    'backend': [('sk', 'ts', 'TypeScript'), ('sk', 'nodejs', 'Node.js'), ('sk', 'nestjs', 'NestJS'),
                ('sk', 'py', 'Python'), ('sk', 'django', 'Django'), ('sk', 'java', 'Java'),
                ('sk', 'spring', 'Spring Boot'), ('sk', 'prisma', 'Prisma')],
    'frontend': [('sk', 'react', 'React'), ('sk', 'nextjs', 'Next.js'), ('sk', 'tailwind', 'Tailwind CSS'),
                 ('sk', 'html', 'HTML'), ('sk', 'css', 'CSS'), ('sk', 'react', 'React Native'),
                 ('si', 'expo', 'Expo', '#ffffff')],
    'databases': [('sk', 'postgres', 'PostgreSQL'), ('own', 'postgis', 'PostGIS'), ('sk', 'redis', 'Redis')],
    'devops': [('sk', 'docker', 'Docker'), ('sk', 'githubactions', 'GitHub Actions'), ('sk', 'aws', 'AWS'),
               ('sk', 'vercel', 'Vercel'), ('si', 'render', 'Render', '#ffffff'),
               ('si', 'neon', 'Neon', '#34D59A'), ('sk', 'git', 'Git'), ('sk', 'jest', 'Jest')],
    'ai': [('own', 'groq', 'Groq'), ('si', 'modelcontextprotocol', 'MCP', '#ffffff'),
           ('si', 'claude', 'Claude Code', '#D97757'), ('sk', 'sklearn', 'scikit-learn')],
    'contact-portfolio': [('own', 'portfolio', 'Portfolio')],
    'contact-linkedin': [('sk', 'linkedin', 'LinkedIn')],
    'contact-email': [('sk', 'gmail', 'Email')],
}

OWN = {
    # Globo terráqueo sobre el azul de PostgreSQL: la extensión geoespacial.
    'postgis': ('<rect width="256" height="256" rx="60" fill="#336791"/>'
                '<g fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round">'
                '<circle cx="128" cy="128" r="72"/><ellipse cx="128" cy="128" rx="32" ry="72"/>'
                '<path d="M56 128h144M66 92h124M66 164h124"/></g>'),
    'groq': ('<rect width="256" height="256" rx="60" fill="#F55036"/>'
             f'<text x="128" y="150" text-anchor="middle" font-family="{FONT}" font-size="76" '
             'font-weight="700" fill="#fff">groq</text>'),
    'portfolio': (f'<rect width="256" height="256" rx="60" fill="{BG}"/>'
                  f'<text x="128" y="158" text-anchor="middle" font-family="{FONT}" font-size="96" '
                  'font-weight="700" fill="rgb(236,128,86)">AR</text>'),
}


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'readme-icons'})
    with urllib.request.urlopen(req, timeout=30) as r:
        text = r.read().decode('utf-8')
    if re.search(r'<script|on\w+=|href="(?!#)', text, re.I):
        sys.exit(f'contenido no esperado en {url}')
    return text


def skillicon(name, n):
    svg = get(f'https://skillicons.dev/icons?i={name}')
    inner = re.search(r'<g transform="translate\(0, 0\)">(.*)</g>', svg, re.S).group(1).strip()
    if inner == 'undefined':
        sys.exit(f'skillicons no tiene {name}')
    ids = set(re.findall(r'id="([^"]+)"', inner))
    for i in ids:  # ids únicos por mosaico para que no choquen dentro de la fila
        inner = inner.replace(f'id="{i}"', f'id="t{n}{i}"').replace(f'#{i})', f'#t{n}{i})').replace(f'"#{i}"', f'"#t{n}{i}"')
    return inner


def simpleicon(slug, color):
    svg = get(f'https://cdn.simpleicons.org/{slug}')
    d = re.search(r'<path d="([^"]+)"', svg).group(1)
    return (f'<rect width="256" height="256" rx="60" fill="{BG}"/>'
            f'<path transform="translate(53 53) scale(6.25)" fill="{color}" d="{d}"/>')


def row(items):
    parts = []
    for n, it in enumerate(items):
        kind, name, label = it[0], it[1], it[2]
        body = skillicon(name, n) if kind == 'sk' else simpleicon(name, it[3]) if kind == 'si' else OWN[name]
        x = n * CELL + (CELL - TILE) / 2
        parts.append(f'<g transform="translate({x:g} 0) scale({TILE / 256:g})">{body}</g>'
                     f'<text x="{n * CELL + CELL / 2:g}" y="66" text-anchor="middle" font-family="{FONT}" '
                     f'font-size="12" fill="{LABEL}">{label}</text>')
    w = len(items) * CELL
    titles = ', '.join(it[2] for it in items)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{H}" viewBox="0 0 {w} {H}" '
            f'role="img"><title>{titles}</title>{"".join(parts)}</svg>\n')


OUT.mkdir(exist_ok=True)
for key, items in ROWS.items():
    (OUT / f'{key}.svg').write_text(row(items), encoding='utf-8', newline='\n')
    print(key, len(items))
