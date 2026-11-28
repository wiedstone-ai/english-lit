"""
Generate 35 distinct, story-relevant cartoon SVG illustrations for every chapter in A1 and A2.
Saves to public/images/<book-id>/<ch-id>.svg
"""
from pathlib import Path

IMG_ROOT = Path(__file__).resolve().parent.parent / "public" / "images"

THEMES = {
    "meadow": ("#BAE6FD", "#E0F2FE", "#86EFAC", "#4ADE80"),
    "forest": ("#CBD5E1", "#E2E8F0", "#6EE7B7", "#34D399"),
    "sunset": ("#FED7AA", "#FEF3C7", "#A7F3D0", "#6EE7B7"),
    "pond": ("#BAE6FD", "#E0F2FE", "#7DD3FC", "#38BDF8"),
    "night": ("#312E81", "#4338CA", "#1E293B", "#334155"),
    "castle": ("#FDE68A", "#FEF3C7", "#BBF7D0", "#86EFAC"),
}

def wrap_svg(theme_key: str, title: str, body: str) -> str:
    sky1, sky2, g1, g2 = THEMES[theme_key]
    is_dark = theme_key == "night"
    sun_or_moon = (
        '<circle cx="550" cy="68" r="28" fill="#FEF08A" opacity="0.95"/>'
        '<circle cx="560" cy="62" r="24" fill="#312E81"/>'
        '<circle cx="110" cy="55" r="3" fill="#FEF9C3"/><circle cx="210" cy="40" r="2.5" fill="#FEF9C3"/>'
        '<circle cx="420" cy="48" r="3" fill="#FEF9C3"/><circle cx="480" cy="90" r="2" fill="#FEF9C3"/>'
        if is_dark else
        '<circle cx="550" cy="70" r="34" fill="#FDE047" stroke="#FACC15" stroke-width="4"/>'
        '<ellipse cx="130" cy="65" rx="45" ry="18" fill="#FFFFFF" opacity="0.85"/>'
        '<ellipse cx="160" cy="60" rx="32" ry="15" fill="#FFFFFF" opacity="0.85"/>'
        '<ellipse cx="360" cy="52" rx="40" ry="15" fill="#FFFFFF" opacity="0.8"/>'
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 360" width="640" height="360">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{sky1}"/>
      <stop offset="100%" stop-color="{sky2}"/>
    </linearGradient>
    <linearGradient id="ground" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{g1}"/>
      <stop offset="100%" stop-color="{g2}"/>
    </linearGradient>
  </defs>
  <rect width="640" height="360" rx="18" fill="url(#sky)"/>
  {sun_or_moon}
  <path d="M0 245 Q160 220 320 242 T640 235 L640 360 L0 360 Z" fill="url(#ground)"/>
  {body}
  <rect x="16" y="314" width="608" height="32" rx="10" fill="#0F172A" opacity="0.72"/>
  <text x="320" y="335" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-size="14" font-weight="700" fill="#FFFFFF">{title}</text>
</svg>'''

def cartoon_tree(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-10" y="0" width="20" height="55" rx="5" fill="#92400E" stroke="#451A03" stroke-width="3"/><circle cx="0" cy="-22" r="34" fill="#22C55E" stroke="#14532D" stroke-width="3"/><circle cx="-22" cy="-10" r="24" fill="#16A34A" stroke="#14532D" stroke-width="3"/><circle cx="22" cy="-10" r="24" fill="#16A34A" stroke="#14532D" stroke-width="3"/></g>'

def cartoon_pig(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="22" ry="18" fill="#F9A8D4" stroke="#831843" stroke-width="2.5"/><circle cx="-12" cy="-15" r="6" fill="#F9A8D4" stroke="#831843" stroke-width="2"/><circle cx="12" cy="-15" r="6" fill="#F9A8D4" stroke="#831843" stroke-width="2"/><ellipse cx="0" cy="4" rx="9" ry="6" fill="#F472B6" stroke="#831843" stroke-width="2"/><circle cx="-3" cy="4" r="1.5" fill="#831843"/><circle cx="3" cy="4" r="1.5" fill="#831843"/><circle cx="-7" cy="-5" r="2.5" fill="#1E293B"/><circle cx="7" cy="-5" r="2.5" fill="#1E293B"/></g>'

def cartoon_wolf(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="18" rx="24" ry="16" fill="#64748B" stroke="#1E293B" stroke-width="2.5"/><circle cx="0" cy="-6" r="19" fill="#94A3B8" stroke="#1E293B" stroke-width="2.5"/><polygon points="-14,-18 -6,-34 0,-18" fill="#64748B" stroke="#1E293B" stroke-width="2"/><polygon points="14,-18 6,-34 0,-18" fill="#64748B" stroke="#1E293B" stroke-width="2"/><ellipse cx="8" cy="-2" rx="11" ry="7" fill="#CBD5E1" stroke="#1E293B" stroke-width="2"/><circle cx="16" cy="-4" r="3" fill="#0F172A"/><circle cx="-4" cy="-10" r="2.5" fill="#FEF08A"/><circle cx="5" cy="-10" r="2.5" fill="#FEF08A"/></g>'

def cartoon_fox(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="-18" cy="18" rx="18" ry="8" fill="#EA580C" stroke="#7C2D12" stroke-width="2.5"/><ellipse cx="0" cy="15" rx="18" ry="14" fill="#F97316" stroke="#7C2D12" stroke-width="2.5"/><circle cx="0" cy="-6" r="17" fill="#F97316" stroke="#7C2D12" stroke-width="2.5"/><polygon points="-14,-16 -8,-34 0,-18" fill="#EA580C" stroke="#7C2D12" stroke-width="2"/><polygon points="14,-16 8,-34 0,-18" fill="#EA580C" stroke="#7C2D12" stroke-width="2"/><ellipse cx="0" cy="0" rx="10" ry="7" fill="#FFF7ED"/><circle cx="0" cy="-1" r="3" fill="#1E293B"/><circle cx="-6" cy="-8" r="2.3" fill="#1E293B"/><circle cx="6" cy="-8" r="2.3" fill="#1E293B"/></g>'

def cartoon_rabbit(x, y, jacket=False, s=1.0):
    body_fill = "#2563EB" if jacket else "#E2E8F0"
    return f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="-7" cy="-32" rx="6" ry="18" fill="#F1F5F9" stroke="#334155" stroke-width="2.5"/><ellipse cx="7" cy="-32" rx="6" ry="18" fill="#F1F5F9" stroke="#334155" stroke-width="2.5"/><ellipse cx="0" cy="18" rx="16" ry="18" fill="{body_fill}" stroke="#1E293B" stroke-width="2.5"/><circle cx="0" cy="-8" r="16" fill="#F8FAFC" stroke="#334155" stroke-width="2.5"/><circle cx="-5" cy="-11" r="2.5" fill="#1E293B"/><circle cx="5" cy="-11" r="2.5" fill="#1E293B"/><ellipse cx="0" cy="-5" rx="3" ry="2" fill="#F472B6"/></g>'

def cartoon_lion(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><circle cx="0" cy="-6" r="28" fill="#B45309" stroke="#451A03" stroke-width="3"/><circle cx="0" cy="-6" r="19" fill="#FBBF24" stroke="#78350F" stroke-width="2.5"/><ellipse cx="0" cy="24" rx="22" ry="16" fill="#F59E0B" stroke="#78350F" stroke-width="2.5"/><circle cx="-6" cy="-10" r="2.5" fill="#1E293B"/><circle cx="6" cy="-10" r="2.5" fill="#1E293B"/><polygon points="-4,-3 4,-3 0,2" fill="#78350F"/></g>'

def cartoon_mouse(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><circle cx="-10" cy="-12" r="9" fill="#CBD5E1" stroke="#475569" stroke-width="2"/><circle cx="10" cy="-12" r="9" fill="#CBD5E1" stroke="#475569" stroke-width="2"/><ellipse cx="0" cy="2" rx="14" ry="11" fill="#94A3B8" stroke="#475569" stroke-width="2"/><circle cx="-4" cy="0" r="2" fill="#1E293B"/><circle cx="4" cy="0" r="2" fill="#1E293B"/><circle cx="0" cy="5" r="2.5" fill="#F472B6"/></g>'

def cartoon_bird(x, y, color="#1E293B", s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="18" ry="13" fill="{color}" stroke="#0F172A" stroke-width="2.5"/><circle cx="14" cy="-8" r="10" fill="{color}" stroke="#0F172A" stroke-width="2.5"/><polygon points="22,-10 34,-6 22,-2" fill="#F59E0B" stroke="#78350F" stroke-width="2"/><circle cx="17" cy="-10" r="2" fill="#FFFFFF"/></g>'

CHAPTER_SCENES = {
    # A1 Folk Tales (6)
    ("a1-folk-tales", "ch-1"): ("meadow", "1. The Three Little Pigs",
        '<rect x="75" y="185" width="90" height="70" fill="#FDE047" stroke="#A16207" stroke-width="3"/><polygon points="65,185 120,140 175,185" fill="#FACC15" stroke="#A16207" stroke-width="3"/>'
        '<rect x="210" y="185" width="90" height="70" fill="#D97706" stroke="#78350F" stroke-width="3"/><polygon points="200,185 255,140 310,185" fill="#B45309" stroke="#78350F" stroke-width="3"/>'
        '<rect x="355" y="170" width="110" height="85" fill="#EF4444" stroke="#7F1D1D" stroke-width="3"/><polygon points="342,170 410,120 478,170" fill="#991B1B" stroke="#7F1D1D" stroke-width="3"/>'
        + cartoon_pig(380, 265, 0.85) + cartoon_pig(425, 265, 0.85) + cartoon_wolf(545, 240, 1.15)),

    ("a1-folk-tales", "ch-2"): ("forest", "2. Little Red Riding Hood",
        cartoon_tree(90, 210, 1.1) + cartoon_tree(540, 205, 1.15)
        + '<path d="M230 310 Q320 265 400 245" stroke="#D97706" stroke-width="26" fill="none" opacity="0.6"/>'
        + '<g transform="translate(240,230)"><path d="M-22 35 L0 -15 L22 35 Z" fill="#DC2626" stroke="#7F1D1D" stroke-width="3"/><circle cx="0" cy="-22" r="15" fill="#FED7AA" stroke="#78350F" stroke-width="2.5"/><path d="M-16,-22 A16,16 0 0,1 16,-22 Z" fill="#DC2626"/></g>'
        + cartoon_wolf(420, 240, 1.0)),

    ("a1-folk-tales", "ch-3"): ("sunset", "3. Goldilocks and the Three Bears",
        '<rect x="110" y="150" width="420" height="125" rx="12" fill="#FEF3C7" stroke="#92400E" stroke-width="3"/>'
        '<rect x="150" y="215" width="340" height="16" rx="4" fill="#B45309"/>'
        '<ellipse cx="215" cy="208" rx="28" ry="12" fill="#EF4444" stroke="#7F1D1D" stroke-width="2.5"/>'
        '<ellipse cx="320" cy="210" rx="22" ry="10" fill="#3B82F6" stroke="#1E3A8A" stroke-width="2.5"/>'
        '<ellipse cx="415" cy="212" rx="16" ry="8" fill="#10B981" stroke="#065F46" stroke-width="2.5"/>'
        '<circle cx="320" cy="145" r="24" fill="#FDE047" stroke="#CA8A04" stroke-width="3"/><circle cx="320" cy="148" r="16" fill="#FED7AA"/>'),

    ("a1-folk-tales", "ch-4"): ("meadow", "4. The Gingerbread Man",
        cartoon_tree(90, 215, 0.9)
        + '<g transform="translate(270,225) rotate(-10)"><circle cx="0" cy="-26" r="18" fill="#B45309" stroke="#451A03" stroke-width="3"/><rect x="-18" y="-8" width="36" height="44" rx="14" fill="#B45309" stroke="#451A03" stroke-width="3"/><circle cx="0" cy="6" r="3.5" fill="#EF4444"/><circle cx="0" cy="20" r="3.5" fill="#22C55E"/><circle cx="-6" cy="-29" r="2.5" fill="#FFFFFF"/><circle cx="6" cy="-29" r="2.5" fill="#FFFFFF"/></g>'
        + cartoon_fox(470, 240, 1.1)),

    ("a1-folk-tales", "ch-5"): ("meadow", "5. The Little Red Hen",
        '<rect x="85" y="160" width="120" height="90" fill="#DC2626" stroke="#7F1D1D" stroke-width="3"/><polygon points="70,160 145,115 220,160" fill="#991B1B" stroke="#7F1D1D" stroke-width="3"/>'
        + cartoon_bird(300, 245, "#EF4444", 1.35)
        + '<ellipse cx="445" cy="252" rx="45" ry="22" fill="#F59E0B" stroke="#78350F" stroke-width="3"/>'
        '<path d="M425 225 Q430 205 425 190 M450 222 Q455 202 450 187" stroke="#FFFFFF" stroke-width="3" fill="none"/>'),

    ("a1-folk-tales", "ch-6"): ("castle", "6. Jack and the Beanstalk",
        '<path d="M220 310 Q190 220 230 140 T210 20" stroke="#16A34A" stroke-width="26" fill="none"/>'
        '<ellipse cx="195" cy="230" rx="22" ry="10" fill="#22C55E" stroke="#14532D" stroke-width="2"/>'
        '<ellipse cx="245" cy="165" rx="24" ry="10" fill="#22C55E" stroke="#14532D" stroke-width="2"/>'
        '<rect x="370" y="95" width="140" height="80" fill="#CBD5E1" stroke="#334155" stroke-width="3"/>'
        '<polygon points="365,95 390,55 415,95" fill="#EF4444"/><polygon points="465,95 490,55 515,95" fill="#EF4444"/>'
        '<ellipse cx="440" cy="252" rx="20" ry="26" fill="#FACC15" stroke="#A16207" stroke-width="3"/>'),

    # A1 Andersen Tales (5)
    ("a1-andersen-tales", "ch-1"): ("pond", "1. The Ugly Duckling",
        '<ellipse cx="320" cy="265" rx="260" ry="50" fill="#0EA5E9" opacity="0.45"/>'
        + cartoon_bird(170, 245, "#94A3B8", 1.05)
        + cartoon_bird(390, 235, "#FFFFFF", 1.45)
        + cartoon_bird(490, 245, "#FFFFFF", 1.35)),

    ("a1-andersen-tales", "ch-2"): ("castle", "2. The Princess and the Pea",
        '<rect x="190" y="235" width="260" height="24" rx="6" fill="#92400E" stroke="#451A03" stroke-width="2.5"/>'
        '<rect x="200" y="212" width="240" height="22" rx="8" fill="#F472B6" stroke="#9D174D" stroke-width="2"/>'
        '<rect x="200" y="190" width="240" height="22" rx="8" fill="#60A5FA" stroke="#1E40AF" stroke-width="2"/>'
        '<rect x="200" y="168" width="240" height="22" rx="8" fill="#FBBF24" stroke="#B45309" stroke-width="2"/>'
        '<rect x="200" y="146" width="240" height="22" rx="8" fill="#A78BFA" stroke="#5B21B6" stroke-width="2"/>'
        '<circle cx="320" cy="236" r="8" fill="#22C55E" stroke="#14532D" stroke-width="2"/>'
        '<polygon points="300,115 310,95 320,110 330,95 340,115" fill="#FACC15" stroke="#A16207" stroke-width="2"/>'),

    ("a1-andersen-tales", "ch-3"): ("castle", "3. The Emperor's New Clothes",
        '<circle cx="320" cy="140" r="24" fill="#FED7AA" stroke="#78350F" stroke-width="2.5"/>'
        '<polygon points="298,120 308,98 320,112 332,98 342,120" fill="#FACC15" stroke="#A16207" stroke-width="2.5"/>'
        '<rect x="292" y="166" width="56" height="74" rx="12" fill="#FFFFFF" stroke="#94A3B8" stroke-width="2.5" stroke-dasharray="6 4"/>'
        '<circle cx="170" cy="240" r="16" fill="#FED7AA" stroke="#78350F" stroke-width="2"/><rect x="155" y="256" width="30" height="35" rx="6" fill="#3B82F6"/>'
        '<circle cx="470" cy="240" r="16" fill="#FED7AA" stroke="#78350F" stroke-width="2"/><rect x="455" y="256" width="30" height="35" rx="6" fill="#10B981"/>'),

    ("a1-andersen-tales", "ch-4"): ("meadow", "4. Thumbelina",
        '<path d="M320 290 L320 190" stroke="#16A34A" stroke-width="8"/>'
        '<ellipse cx="285" cy="185" rx="35" ry="22" fill="#F472B6" stroke="#9D174D" stroke-width="2.5"/>'
        '<ellipse cx="355" cy="185" rx="35" ry="22" fill="#F472B6" stroke="#9D174D" stroke-width="2.5"/>'
        '<ellipse cx="320" cy="195" rx="38" ry="20" fill="#FBCFE8" stroke="#9D174D" stroke-width="2.5"/>'
        '<circle cx="320" cy="162" r="14" fill="#FED7AA" stroke="#78350F" stroke-width="2"/>'
        + cartoon_bird(480, 120, "#38BDF8", 1.1)),

    ("a1-andersen-tales", "ch-5"): ("pond", "5. The Steadfast Tin Soldier",
        '<polygon points="210,240 430,240 390,285 250,285" fill="#F8FAFC" stroke="#475569" stroke-width="3"/>'
        '<polygon points="320,170 365,240 275,240" fill="#E2E8F0" stroke="#475569" stroke-width="2.5"/>'
        '<rect x="306" y="175" width="28" height="44" rx="5" fill="#EF4444" stroke="#7F1D1D" stroke-width="2.5"/>'
        '<circle cx="320" cy="158" r="13" fill="#FED7AA" stroke="#78350F" stroke-width="2"/>'
        '<rect x="308" y="138" width="24" height="12" fill="#1E3A8A"/>'),

    # A2 Aesop's Fables (20)
    ("aesop-fables", "ch-1"): ("meadow", "1. The Tortoise and the Hare",
        '<path d="M50 285 L590 285" stroke="#F59E0B" stroke-width="6" stroke-dasharray="12 8"/>'
        + cartoon_tree(160, 200, 1.0)
        + '<g transform="translate(170,260)"><ellipse cx="0" cy="0" rx="28" ry="18" fill="#16A34A" stroke="#14532D" stroke-width="3"/><circle cx="28" cy="-4" r="10" fill="#86EFAC" stroke="#14532D" stroke-width="2.5"/></g>'
        + cartoon_rabbit(440, 250, False, 1.1)),

    ("aesop-fables", "ch-2"): ("sunset", "2. The Fox and the Grapes",
        cartoon_tree(440, 170, 1.25)
        + '<circle cx="400" cy="165" r="9" fill="#7E22CE"/><circle cx="414" cy="165" r="9" fill="#7E22CE"/><circle cx="407" cy="178" r="9" fill="#9333EA"/><circle cx="407" cy="190" r="8" fill="#7E22CE"/>'
        + cartoon_fox(240, 235, 1.2)),

    ("aesop-fables", "ch-3"): ("forest", "3. The Boy Who Cried Wolf",
        '<ellipse cx="170" cy="255" rx="24" ry="16" fill="#FFFFFF" stroke="#64748B" stroke-width="2.5"/><circle cx="192" cy="248" r="9" fill="#1E293B"/>'
        '<ellipse cx="240" cy="260" rx="24" ry="16" fill="#FFFFFF" stroke="#64748B" stroke-width="2.5"/><circle cx="262" cy="253" r="9" fill="#1E293B"/>'
        + cartoon_wolf(480, 240, 1.15)),

    ("aesop-fables", "ch-4"): ("forest", "4. The Lion and the Mouse",
        cartoon_lion(250, 235, 1.35) + cartoon_mouse(420, 255, 1.25)),

    ("aesop-fables", "ch-5"): ("sunset", "5. The Ant and the Grasshopper",
        '<g transform="translate(210,255)"><circle cx="-18" cy="0" r="10" fill="#1E293B"/><circle cx="0" cy="-2" r="9" fill="#1E293B"/><circle cx="16" cy="-6" r="10" fill="#1E293B"/></g>'
        '<g transform="translate(430,245)"><ellipse cx="0" cy="0" rx="26" ry="11" fill="#22C55E" stroke="#14532D" stroke-width="2.5"/><path d="M-10,6 L-24,24 M10,6 L24,24" stroke="#14532D" stroke-width="3"/></g>'),

    ("aesop-fables", "ch-6"): ("meadow", "6. The Crow and the Pitcher",
        '<path d="M280 280 L360 280 L350 180 L290 180 Z" fill="#D97706" stroke="#78350F" stroke-width="3"/>'
        '<rect x="292" y="215" width="56" height="62" fill="#38BDF8" opacity="0.65"/>'
        + cartoon_bird(265, 145, "#1E293B", 1.25)
        + '<circle cx="320" cy="175" r="6" fill="#64748B"/>'),

    ("aesop-fables", "ch-7"): ("pond", "7. The Dog and His Shadow",
        '<rect x="120" y="215" width="400" height="18" rx="6" fill="#92400E" stroke="#451A03" stroke-width="2.5"/>'
        '<g transform="translate(320,185)"><ellipse cx="0" cy="10" rx="26" ry="15" fill="#D97706" stroke="#78350F" stroke-width="2.5"/><circle cx="22" cy="-5" r="14" fill="#D97706" stroke="#78350F" stroke-width="2.5"/><ellipse cx="38" cy="2" rx="10" ry="6" fill="#EF4444"/></g>'
        '<ellipse cx="320" cy="272" rx="180" ry="28" fill="#0EA5E9" opacity="0.45"/>'),

    ("aesop-fables", "ch-8"): ("sunset", "8. The Town Mouse and the Country Mouse",
        '<rect x="90" y="130" width="120" height="130" fill="#64748B" stroke="#1E293B" stroke-width="3"/>'
        + cartoon_mouse(260, 250, 1.25)
        + cartoon_mouse(390, 250, 1.25)
        + '<polygon points="315,240 345,240 345,260 315,260" fill="#FACC15" stroke="#A16207" stroke-width="2"/>'),

    ("aesop-fables", "ch-9"): ("meadow", "9. The Goose with the Golden Eggs",
        cartoon_bird(270, 235, "#FFFFFF", 1.5)
        + '<ellipse cx="410" cy="255" rx="22" ry="28" fill="#FACC15" stroke="#A16207" stroke-width="3"/>'
        '<ellipse cx="465" cy="258" rx="20" ry="25" fill="#FDE047" stroke="#A16207" stroke-width="3"/>'),

    ("aesop-fables", "ch-10"): ("meadow", "10. The Wind and the Sun",
        '<path d="M90 120 Q160 100 220 125 T310 115" stroke="#38BDF8" stroke-width="6" fill="none"/>'
        '<path d="M110 145 Q170 130 230 150" stroke="#7DD3FC" stroke-width="5" fill="none"/>'
        '<circle cx="320" cy="195" r="16" fill="#FED7AA" stroke="#78350F" stroke-width="2.5"/>'
        '<path d="M295 215 L345 215 L355 275 L285 275 Z" fill="#B45309" stroke="#451A03" stroke-width="2.5"/>'),

    ("aesop-fables", "ch-11"): ("night", "11. Belling the Cat",
        '<g transform="translate(240,225)"><circle cx="-18" cy="-24" r="10" fill="#F97316"/><circle cx="18" cy="-24" r="10" fill="#F97316"/><circle cx="0" cy="-6" r="24" fill="#FB923C" stroke="#7C2D12" stroke-width="2.5"/><circle cx="-8" cy="-10" r="3" fill="#1E293B"/><circle cx="8" cy="-10" r="3" fill="#1E293B"/></g>'
        '<circle cx="240" cy="222" r="9" fill="#FACC15" stroke="#A16207" stroke-width="2"/>'
        + cartoon_mouse(430, 255, 1.2) + cartoon_mouse(485, 255, 1.1)),

    ("aesop-fables", "ch-12"): ("forest", "12. The Fox and the Crow",
        cartoon_tree(240, 180, 1.2)
        + cartoon_bird(245, 125, "#1E293B", 1.2)
        + '<polygon points="270,130 290,130 280,145" fill="#FACC15"/>'
        + cartoon_fox(430, 240, 1.2)),

    ("aesop-fables", "ch-13"): ("meadow", "13. The Milkmaid and Her Pail",
        '<circle cx="320" cy="165" r="18" fill="#FED7AA" stroke="#78350F" stroke-width="2.5"/>'
        '<path d="M290 190 L350 190 L365 275 L275 275 Z" fill="#EC4899" stroke="#831843" stroke-width="2.5"/>'
        '<rect x="300" y="122" width="40" height="28" rx="4" fill="#CBD5E1" stroke="#334155" stroke-width="2.5"/>'),

    ("aesop-fables", "ch-14"): ("sunset", "14. The Bundle of Sticks",
        '<g transform="translate(320,235) rotate(-8)">'
        '<rect x="-90" y="-16" width="180" height="10" rx="4" fill="#92400E" stroke="#451A03" stroke-width="2"/>'
        '<rect x="-90" y="-4" width="180" height="10" rx="4" fill="#B45309" stroke="#451A03" stroke-width="2"/>'
        '<rect x="-90" y="8" width="180" height="10" rx="4" fill="#78350F" stroke="#451A03" stroke-width="2"/>'
        '<rect x="-10" y="-22" width="20" height="46" rx="4" fill="#EF4444"/></g>'),

    ("aesop-fables", "ch-15"): ("forest", "15. The Wolf in Sheep's Clothing",
        '<ellipse cx="220" cy="252" rx="26" ry="18" fill="#FFFFFF" stroke="#64748B" stroke-width="2.5"/>'
        '<ellipse cx="380" cy="245" rx="34" ry="22" fill="#F8FAFC" stroke="#475569" stroke-width="3"/>'
        + cartoon_wolf(405, 228, 0.9)),

    ("aesop-fables", "ch-16"): ("meadow", "16. The Fox and the Stork",
        cartoon_fox(210, 240, 1.15)
        + '<ellipse cx="315" cy="262" rx="32" ry="9" fill="#CBD5E1" stroke="#475569" stroke-width="2"/>'
        + '<g transform="translate(440,220)"><ellipse cx="0" cy="20" rx="18" ry="24" fill="#FFFFFF" stroke="#475569" stroke-width="2.5"/><circle cx="-4" cy="-20" r="11" fill="#FFFFFF" stroke="#475569" stroke-width="2.5"/><polygon points="-14,-22 -42,-16 -14,-12" fill="#F97316"/></g>'),

    ("aesop-fables", "ch-17"): ("pond", "17. The Frogs Who Wanted a King",
        '<ellipse cx="320" cy="262" rx="250" ry="45" fill="#0EA5E9" opacity="0.45"/>'
        '<rect x="220" y="240" width="180" height="28" rx="10" fill="#92400E" stroke="#451A03" stroke-width="2.5"/>'
        '<circle cx="270" cy="230" r="14" fill="#22C55E" stroke="#14532D" stroke-width="2.5"/>'
        '<circle cx="340" cy="230" r="14" fill="#16A34A" stroke="#14532D" stroke-width="2.5"/>'),

    ("aesop-fables", "ch-18"): ("forest", "18. The Bear and the Two Travelers",
        cartoon_tree(190, 200, 1.25)
        + '<g transform="translate(420,230)"><circle cx="0" cy="-16" r="22" fill="#78350F" stroke="#451A03" stroke-width="3"/><ellipse cx="0" cy="22" rx="28" ry="22" fill="#92400E" stroke="#451A03" stroke-width="3"/></g>'),

    ("aesop-fables", "ch-19"): ("castle", "19. The Peacock and Juno",
        '<g transform="translate(320,225)"><ellipse cx="0" cy="-25" rx="75" ry="50" fill="#0D9488" stroke="#134E4A" stroke-width="3"/><circle cx="-35" cy="-40" r="8" fill="#FACC15"/><circle cx="0" cy="-52" r="8" fill="#FACC15"/><circle cx="35" cy="-40" r="8" fill="#FACC15"/><ellipse cx="0" cy="18" rx="18" ry="24" fill="#1D4ED8"/></g>'),

    ("aesop-fables", "ch-20"): ("meadow", "20. The Donkey in the Lion's Skin",
        '<g transform="translate(320,235)"><ellipse cx="0" cy="15" rx="34" ry="20" fill="#F59E0B" stroke="#78350F" stroke-width="3"/><circle cx="-26" cy="-10" r="16" fill="#94A3B8" stroke="#334155" stroke-width="2.5"/><ellipse cx="-32" cy="-32" rx="5" ry="14" fill="#94A3B8" stroke="#334155" stroke-width="2"/><ellipse cx="-20" cy="-32" rx="5" ry="14" fill="#94A3B8" stroke="#334155" stroke-width="2"/></g>'),

    # A2 Peter Rabbit (4)
    ("a2-peter-rabbit", "ch-1"): ("meadow", "1. The Tale of Peter Rabbit",
        '<rect x="75" y="175" width="490" height="12" fill="#92400E"/><rect x="140" y="150" width="12" height="100" fill="#92400E"/><rect x="490" y="150" width="12" height="100" fill="#92400E"/>'
        + cartoon_rabbit(300, 232, True, 1.35)
        + '<polygon points="410,245 430,245 420,275" fill="#F97316"/><polygon points="455,245 475,245 465,275" fill="#F97316"/>'),

    ("a2-peter-rabbit", "ch-2"): ("meadow", "2. The Tale of Benjamin Bunny",
        cartoon_rabbit(240, 235, True, 1.25)
        + cartoon_rabbit(360, 235, False, 1.2)
        + '<circle cx="465" cy="252" r="14" fill="#C084FC" stroke="#6B21A8" stroke-width="2"/>'),

    ("a2-peter-rabbit", "ch-3"): ("forest", "3. The Tale of Jemima Puddle-Duck",
        cartoon_bird(240, 235, "#FFFFFF", 1.55)
        + '<polygon points="262,195 288,195 280,175 268,175" fill="#EC4899"/>'
        + cartoon_fox(450, 235, 1.15)),

    ("a2-peter-rabbit", "ch-4"): ("sunset", "4. The Tale of Mrs. Tiggy-Winkle",
        '<g transform="translate(270,235)"><ellipse cx="0" cy="8" rx="34" ry="24" fill="#78350F" stroke="#451A03" stroke-width="3"/><ellipse cx="18" cy="14" rx="18" ry="14" fill="#FED7AA" stroke="#78350F" stroke-width="2"/><rect x="-15" y="-2" width="32" height="28" rx="6" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/></g>'
        '<rect x="385" y="215" width="75" height="45" rx="6" fill="#CBD5E1" stroke="#475569" stroke-width="2.5"/>'),
}


def main():
    count = 0
    for (book_id, ch_id), (theme, title, body) in CHAPTER_SCENES.items():
        out_dir = IMG_ROOT / book_id
        out_dir.mkdir(parents=True, exist_ok=True)
        svg = wrap_svg(theme, title, body)
        (out_dir / f"{ch_id}.svg").write_text(svg, encoding="utf-8")
        count += 1
    print(f"Generated {count} cartoon chapter SVG illustrations.")


if __name__ == "__main__":
    main()
