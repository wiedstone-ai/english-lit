"""
Generate 35 expressive, organic storybook-style cartoon SVG illustrations
for every chapter in Level A1 and Level A2.
Uses layered gradients, cubic Bezier curves, expressive faces, and natural scenery.
"""
from pathlib import Path

IMG_ROOT = Path(__file__).resolve().parent.parent / "public" / "images"

PALETTES = {
    "meadow": ("#7DD3FC", "#E0F2FE", "#86EFAC", "#22C55E", "#15803D"),
    "forest": ("#93C5FD", "#DBEAFE", "#6EE7B7", "#10B981", "#065F46"),
    "sunset": ("#FDBA74", "#FEF3C7", "#A7F3D0", "#34D399", "#047857"),
    "pond": ("#7DD3FC", "#E0F2FE", "#6EE7B7", "#0EA5E9", "#0369A1"),
    "night": ("#1E1B4B", "#4338CA", "#334155", "#1E293B", "#0F172A"),
    "castle": ("#FDE68A", "#FFFBEB", "#BBF7D0", "#4ADE80", "#166534"),
}


def scene_wrap(palette: str, title: str, content: str) -> str:
    s1, s2, h1, h2, h3 = PALETTES[palette]
    is_night = palette == "night"
    sky_decor = (
        '<circle cx="545" cy="65" r="28" fill="#FEF08A"/>'
        '<circle cx="557" cy="58" r="24" fill="#1E1B4B"/>'
        '<g fill="#FEF9C3" opacity="0.9">'
        '<circle cx="95" cy="48" r="2.5"/><circle cx="195" cy="70" r="2"/>'
        '<circle cx="310" cy="42" r="2.5"/><circle cx="430" cy="62" r="2"/>'
        '</g>'
        if is_night else
        '<circle cx="545" cy="66" r="32" fill="url(#sunGrad)"/>'
        '<g fill="#FFFFFF" opacity="0.88">'
        '<path d="M80,72 C70,72 64,63 72,56 C74,45 92,43 99,51 C109,46 123,53 121,64 C128,69 122,76 112,76 Z"/>'
        '<path d="M310,56 C302,56 297,49 304,43 C306,34 321,33 327,39 C335,35 347,41 345,50 C351,54 346,60 338,60 Z"/>'
        '</g>'
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 360" width="640" height="360">
  <defs>
    <linearGradient id="skyGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{s1}"/>
      <stop offset="100%" stop-color="{s2}"/>
    </linearGradient>
    <radialGradient id="sunGrad" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FEF08A"/>
      <stop offset="70%" stop-color="#FACC15"/>
      <stop offset="100%" stop-color="#F59E0B" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="hillBack" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{h1}"/>
      <stop offset="100%" stop-color="{h2}"/>
    </linearGradient>
    <linearGradient id="hillFront" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{h2}"/>
      <stop offset="100%" stop-color="{h3}"/>
    </linearGradient>
    <filter id="softShadow" x="-15%" y="-15%" width="130%" height="130%">
      <feDropShadow dx="0" dy="4" stdDeviation="3" flood-color="#0F172A" flood-opacity="0.18"/>
    </filter>
  </defs>
  <rect width="640" height="360" rx="18" fill="url(#skyGrad)"/>
  {sky_decor}
  <path d="M0,225 C140,190 280,245 440,210 C530,190 595,215 640,225 L640,360 L0,360 Z" fill="url(#hillBack)" opacity="0.75"/>
  <path d="M0,255 C180,235 340,275 510,245 C570,235 615,248 640,255 L640,360 L0,360 Z" fill="url(#hillFront)"/>
  <g filter="url(#softShadow)">
    {content}
  </g>
  <rect x="20" y="315" width="600" height="30" rx="10" fill="#0F172A" fill-opacity="0.76"/>
  <text x="320" y="335" text-anchor="middle" font-family="Inter, Segoe UI, sans-serif" font-size="13.5" font-weight="700" fill="#FFFFFF">{title}</text>
</svg>'''


def eye(x, y, iris="#1E293B", r=3.5):
    return (
        f'<ellipse cx="{x}" cy="{y}" rx="{r+1.5}" ry="{r+2.2}" fill="#FFFFFF" stroke="#1E293B" stroke-width="1.2"/>'
        f'<circle cx="{x+0.5}" cy="{y+0.3}" r="{r-0.6}" fill="{iris}"/>'
        f'<circle cx="{x-0.6}" cy="{y-1.0}" r="1.2" fill="#FFFFFF"/>'
    )


def tree_organic(x, y, s=1.0):
    return (
        f'<g transform="translate({x},{y}) scale({s})">'
        '<path d="M-8,48 C-6,22 -7,5 -12,-8 L12,-8 C7,5 6,22 10,48 C4,51 -4,51 -8,48 Z" fill="#854D0E" stroke="#422006" stroke-width="2.2"/>'
        '<path d="M-42,-12 C-50,-32 -32,-56 -10,-52 C2,-68 30,-62 34,-42 C52,-38 52,-12 34,-2 C18,6 -22,6 -42,-12 Z" fill="#22C55E" stroke="#14532D" stroke-width="2.4"/>'
        '<path d="M-24,-28 C-16,-44 10,-46 20,-30" stroke="#86EFAC" stroke-width="4" stroke-linecap="round" fill="none" opacity="0.65"/>'
        '</g>'
    )


def char_pig(x, y, s=1.0):
    return (
        f'<g transform="translate({x},{y}) scale({s})">'
        '<path d="M-18,16 C-26,30 -20,44 0,44 C20,44 26,30 18,16 Z" fill="#F472B6" stroke="#831843" stroke-width="2.2"/>'
        '<path d="M-12,38 L-12,48 M12,38 L12,48" stroke="#831843" stroke-width="4" stroke-linecap="round"/>'
        '<path d="M-20,-16 C-28,-32 -10,-36 -6,-20 C-2,-22 2,-22 6,-20 C10,-36 28,-32 20,-16 C25,-4 22,16 0,18 C-22,16 -25,-4 -20,-16 Z" fill="#FBCFE8" stroke="#831843" stroke-width="2.2"/>'
        '<ellipse cx="0" cy="4" rx="9" ry="6.5" fill="#F472B6" stroke="#831843" stroke-width="1.8"/>'
        '<circle cx="-3" cy="4" r="1.5" fill="#831843"/><circle cx="3" cy="4" r="1.5" fill="#831843"/>'
        + eye(-8, -5, "#1E293B", 3) + eye(8, -5, "#1E293B", 3) +
        '<path d="M-6,12 Q0,16 6,12" stroke="#831843" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
        '</g>'
    )


def char_wolf(x, y, s=1.0, blowing=False):
    mouth = '<circle cx="-18" cy="4" r="4" fill="#1E293B"/><path d="M-26,4 Q-45,-2 -58,6 M-26,8 Q-44,14 -56,12" stroke="#E0F2FE" stroke-width="2.5" fill="none" stroke-linecap="round"/>' if blowing else '<path d="M-14,6 Q-6,12 2,6" stroke="#1E293B" stroke-width="2" fill="none"/>'
    return (
        f'<g transform="translate({x},{y}) scale({s})">'
        '<path d="M22,22 C44,12 52,24 42,36 C32,44 20,36 16,28 Z" fill="#64748B" stroke="#1E293B" stroke-width="2.2"/>'
        '<path d="M-14,14 C-22,32 -18,48 6,48 C26,48 28,28 18,12 Z" fill="#94A3B8" stroke="#1E293B" stroke-width="2.2"/>'
        '<path d="M-16,-16 C-20,-34 -6,-34 -2,-18 C4,-20 10,-20 14,-18 C20,-34 30,-28 22,-12 C26,2 16,16 -2,16 C-18,16 -28,6 -24,-2 C-22,-8 -18,-12 -16,-16 Z" fill="#94A3B8" stroke="#1E293B" stroke-width="2.2"/>'
        '<path d="M-24,0 C-18,10 -6,12 2,6 L-4,-2 Z" fill="#E2E8F0"/>'
        '<circle cx="-24" cy="-1" r="3.5" fill="#0F172A"/>'
        + eye(-9, -7, "#F59E0B", 3.2) + eye(4, -7, "#F59E0B", 3.2) + mouth +
        '</g>'
    )


def char_fox(x, y, s=1.0):
    return (
        f'<g transform="translate({x},{y}) scale({s})">'
        '<path d="M-18,22 C-46,8 -54,28 -36,40 C-22,46 -12,38 -10,30 Z" fill="#EA580C" stroke="#7C2D12" stroke-width="2.2"/>'
        '<path d="M-44,24 C-48,30 -44,36 -38,38 C-34,34 -38,26 -44,24 Z" fill="#FFF7ED"/>'
        '<path d="M-14,12 C-20,30 -14,46 4,46 C20,46 22,28 14,12 Z" fill="#F97316" stroke="#7C2D12" stroke-width="2.2"/>'
        '<path d="M-6,16 C-8,30 -4,42 4,42 C10,42 12,30 8,16 Z" fill="#FFEDD5"/>'
        '<path d="M-16,-14 C-22,-32 -8,-34 -2,-18 C2,-20 6,-20 10,-18 C16,-34 28,-30 20,-12 C26,0 16,14 2,14 C-14,14 -24,2 -16,-14 Z" fill="#F97316" stroke="#7C2D12" stroke-width="2.2"/>'
        '<path d="M-14,4 Q2,14 18,4 Q8,14 2,14 Q-6,14 -14,4 Z" fill="#FFF7ED"/>'
        '<circle cx="2" cy="4" r="3" fill="#1E293B"/>'
        + eye(-5, -6, "#1E293B", 3) + eye(9, -6, "#1E293B", 3) +
        '<path d="M-2,9 Q2,12 7,9" stroke="#7C2D12" stroke-width="1.6" fill="none"/>'
        '</g>'
    )


def char_rabbit(x, y, s=1.0, blue_jacket=False):
    coat = "#2563EB" if blue_jacket else "#F8FAFC"
    coat_stroke = "#1E3A8A" if blue_jacket else "#475569"
    return (
        f'<g transform="translate({x},{y}) scale({s})">'
        '<path d="M-10,-18 C-16,-44 -4,-52 0,-22" fill="#F8FAFC" stroke="#475569" stroke-width="2.2"/>'
        '<path d="M6,-18 C12,-48 22,-44 12,-18" fill="#F8FAFC" stroke="#475569" stroke-width="2.2"/>'
        '<path d="M-7,-24 C-10,-38 -4,-42 -2,-24" fill="#FBCFE8"/>'
        '<path d="M8,-24 C11,-40 16,-38 11,-24" fill="#FBCFE8"/>'
        f'<path d="M-14,12 C-20,28 -16,46 2,46 C18,46 22,28 14,12 Z" fill="{coat}" stroke="{coat_stroke}" stroke-width="2.2"/>'
        '<path d="M-16,-8 C-18,-22 18,-22 16,-8 C18,6 10,14 0,14 C-12,14 -18,6 -16,-8 Z" fill="#FFFFFF" stroke="#475569" stroke-width="2.2"/>'
        + eye(-6, -6, "#1E293B", 3) + eye(7, -6, "#1E293B", 3) +
        '<ellipse cx="0.5" cy="1" rx="3" ry="2" fill="#F472B6"/>'
        '<path d="M-12,2 L-22,0 M-12,5 L-22,6 M13,2 L23,0 M13,5 L23,6" stroke="#94A3B8" stroke-width="1.4"/>'
        '</g>'
    )


def char_lion(x, y, s=1.0):
    return (
        f'<g transform="translate({x},{y}) scale({s})">'
        '<path d="M-24,26 C-42,24 -44,6 -36,4" stroke="#B45309" stroke-width="4" fill="none" stroke-linecap="round"/>'
        '<ellipse cx="-36" cy="4" rx="5" ry="4" fill="#78350F"/>'
        '<path d="M-18,16 C-26,34 -20,50 4,50 C26,50 30,32 20,16 Z" fill="#F59E0B" stroke="#78350F" stroke-width="2.2"/>'
        '<path d="M-26,-16 C-34,-26 -24,-38 -12,-34 C-4,-44 10,-44 18,-34 C30,-38 38,-24 30,-14 C36,-2 30,14 18,18 C8,24 -12,24 -22,14 C-34,8 -34,-6 -26,-16 Z" fill="#B45309" stroke="#451A03" stroke-width="2.4"/>'
        '<path d="M-16,-10 C-18,-24 18,-24 20,-10 C22,6 12,14 2,14 C-10,14 -18,6 -16,-10 Z" fill="#FCD34D" stroke="#78350F" stroke-width="2"/>'
        + eye(-6, -8, "#78350F", 3.2) + eye(9, -8, "#78350F", 3.2) +
        '<polygon points="-3,-1 6,-1 1.5,4" fill="#78350F"/>'
        '<path d="M-5,7 Q1.5,11 8,7" stroke="#78350F" stroke-width="1.8" fill="none"/>'
        '</g>'
    )


def char_mouse(x, y, s=1.0):
    return (
        f'<g transform="translate({x},{y}) scale({s})">'
        '<path d="M16,22 C36,24 42,10 34,4" stroke="#94A3B8" stroke-width="3" fill="none" stroke-linecap="round"/>'
        '<circle cx="-11" cy="-16" r="10" fill="#CBD5E1" stroke="#475569" stroke-width="2"/><circle cx="-11" cy="-16" r="5" fill="#FBCFE8"/>'
        '<circle cx="11" cy="-16" r="10" fill="#CBD5E1" stroke="#475569" stroke-width="2"/><circle cx="11" cy="-16" r="5" fill="#FBCFE8"/>'
        '<path d="M-14,10 C-18,24 -12,34 0,34 C14,34 18,22 14,10 C16,-4 10,-14 0,-14 C-10,-14 -16,-4 -14,10 Z" fill="#94A3B8" stroke="#475569" stroke-width="2"/>'
        + eye(-5, -4, "#1E293B", 2.5) + eye(5, -4, "#1E293B", 2.5) +
        '<circle cx="0" cy="3" r="2.8" fill="#F472B6"/>'
        '</g>'
    )


def char_bird(x, y, fill="#1E293B", stroke="#0F172A", s=1.0):
    return (
        f'<g transform="translate({x},{y}) scale({s})">'
        f'<path d="M-24,4 C-14,-14 8,-14 18,-2 C24,-10 34,-6 34,2 C34,12 24,18 12,18 C-4,18 -18,12 -24,4 Z" fill="{fill}" stroke="{stroke}" stroke-width="2.2"/>'
        f'<path d="M-12,2 C-2,-6 8,-2 6,8 C-2,12 -10,8 -12,2 Z" fill="{fill}" stroke="{stroke}" stroke-width="1.8" opacity="0.85"/>'
        '<polygon points="33,-1 46,3 33,7" fill="#F59E0B" stroke="#78350F" stroke-width="1.8"/>'
        + eye(26, 0, "#0F172A", 2.6) +
        '</g>'
    )


def char_girl(x, y, dress="#DC2626", hood=False, s=1.0):
    head = (
        '<path d="M-18,-26 C-18,-44 18,-44 18,-26 C20,-12 14,-8 10,-10 C4,-14 -4,-14 -10,-10 C-14,-8 -20,-12 -18,-26 Z" fill="#DC2626" stroke="#7F1D1D" stroke-width="2"/>'
        if hood else
        '<path d="M-16,-26 C-16,-42 16,-42 16,-26 C18,-16 14,-12 10,-16 C4,-22 -4,-22 -10,-16 C-14,-12 -18,-16 -16,-26 Z" fill="#FACC15" stroke="#A16207" stroke-width="2"/>'
    )
    return (
        f'<g transform="translate({x},{y}) scale({s})">'
        f'<path d="M-14,0 L14,0 L24,42 L-24,42 Z" fill="{dress}" stroke="#1E293B" stroke-width="2.2"/>'
        '<circle cx="0" cy="-20" r="14" fill="#FED7AA" stroke="#78350F" stroke-width="2"/>'
        + head + eye(-5, -20, "#1E293B", 2.5) + eye(5, -20, "#1E293B", 2.5) +
        '<path d="M-4,-12 Q0,-9 4,-12" stroke="#9A3412" stroke-width="1.6" fill="none"/>'
        '</g>'
    )


def char_tortoise(x, y, s=1.0):
    return (
        f'<g transform="translate({x},{y}) scale({s})">'
        '<path d="M-18,16 L-18,28 M-6,18 L-6,28 M10,18 L10,28 M20,16 L20,28" stroke="#15803D" stroke-width="5" stroke-linecap="round"/>'
        '<path d="M-28,14 C-28,-12 24,-12 24,14 Z" fill="#16A34A" stroke="#14532D" stroke-width="2.4"/>'
        '<path d="M-14,2 Q-2,-6 10,2 M-18,10 Q-2,2 14,10" stroke="#86EFAC" stroke-width="2" fill="none"/>'
        '<path d="M22,6 C34,2 40,8 36,16 C30,20 22,16 20,12 Z" fill="#86EFAC" stroke="#14532D" stroke-width="2"/>'
        + eye(31, 8, "#1E293B", 2.4) +
        '</g>'
    )


SCENES = {
    # A1 Folk Tales
    ("a1-folk-tales", "ch-1"): ("meadow", "1. The Three Little Pigs",
        '<path d="M60,255 L60,195 L105,155 L150,195 L150,255 Z" fill="#FDE047" stroke="#A16207" stroke-width="2.5"/>'
        '<path d="M180,255 L180,190 L225,150 L270,190 L270,255 Z" fill="#D97706" stroke="#78350F" stroke-width="2.5"/>'
        '<path d="M310,255 L310,175 L370,128 L430,175 L430,255 Z" fill="#EF4444" stroke="#7F1D1D" stroke-width="2.8"/>'
        '<rect x="355" y="210" width="30" height="45" rx="4" fill="#78350F"/>'
        + char_pig(340, 240, 0.8) + char_pig(398, 240, 0.8) + char_wolf(525, 225, 1.05, blowing=True)),

    ("a1-folk-tales", "ch-2"): ("forest", "2. Little Red Riding Hood",
        tree_organic(90, 200, 1.15) + tree_organic(545, 195, 1.2)
        + '<path d="M180,310 C250,275 340,260 440,240" stroke="#FDE68A" stroke-width="24" fill="none" opacity="0.65"/>'
        + char_girl(235, 235, "#DC2626", hood=True, s=1.15)
        + char_wolf(420, 232, 1.0)),

    ("a1-folk-tales", "ch-3"): ("sunset", "3. Goldilocks and the Three Bears",
        '<rect x="115" y="160" width="410" height="120" rx="16" fill="#FFFBEB" stroke="#92400E" stroke-width="3"/>'
        '<path d="M150,225 L490,225" stroke="#B45309" stroke-width="14" stroke-linecap="round"/>'
        '<path d="M190,218 C190,196 240,196 240,218 Z" fill="#EF4444" stroke="#7F1D1D" stroke-width="2"/>'
        '<path d="M298,218 C298,200 340,200 340,218 Z" fill="#3B82F6" stroke="#1E3A8A" stroke-width="2"/>'
        '<path d="M402,218 C402,205 432,205 432,218 Z" fill="#10B981" stroke="#065F46" stroke-width="2"/>'
        + char_girl(320, 145, "#F59E0B", hood=False, s=0.95)),

    ("a1-folk-tales", "ch-4"): ("meadow", "4. The Gingerbread Man",
        tree_organic(95, 205, 1.0)
        + '<g transform="translate(260,235) rotate(-12)">'
        '<path d="M-16,-22 C-20,-40 20,-40 16,-22 C28,-14 28,2 14,4 L18,32 C12,38 4,34 0,20 C-4,34 -12,38 -18,32 L-14,4 C-28,2 -28,-14 -16,-22 Z" fill="#B45309" stroke="#451A03" stroke-width="2.5"/>'
        + eye(-6, -26, "#1E293B", 2.4) + eye(6, -26, "#1E293B", 2.4) +
        '<circle cx="0" cy="-4" r="3" fill="#EF4444"/><circle cx="0" cy="8" r="3" fill="#22C55E"/></g>'
        + char_fox(465, 232, 1.1)),

    ("a1-folk-tales", "ch-5"): ("meadow", "5. The Little Red Hen",
        '<path d="M85,250 L85,175 L145,130 L205,175 L205,250 Z" fill="#DC2626" stroke="#7F1D1D" stroke-width="2.8"/>'
        + char_bird(300, 238, "#EF4444", "#7F1D1D", 1.3)
        + '<path d="M400,258 C400,225 490,225 490,258 Z" fill="#F59E0B" stroke="#78350F" stroke-width="2.5"/>'
        '<path d="M425,222 Q432,202 426,188 M452,218 Q458,198 452,184" stroke="#FFFFFF" stroke-width="3" fill="none" stroke-linecap="round"/>'),

    ("a1-folk-tales", "ch-6"): ("castle", "6. Jack and the Beanstalk",
        '<path d="M210,305 C175,230 245,165 205,95 C185,55 225,20 215,0" stroke="#16A34A" stroke-width="22" fill="none" stroke-linecap="round"/>'
        '<path d="M192,225 C160,210 165,245 198,235 Z" fill="#22C55E" stroke="#14532D" stroke-width="2"/>'
        '<path d="M225,155 C260,140 255,175 220,165 Z" fill="#22C55E" stroke="#14532D" stroke-width="2"/>'
        '<path d="M375,165 L375,90 L405,60 L435,90 L475,90 L505,60 L535,90 L535,165 Z" fill="#CBD5E1" stroke="#334155" stroke-width="2.5"/>'
        '<ellipse cx="455" cy="245" rx="22" ry="28" fill="#FACC15" stroke="#A16207" stroke-width="2.8"/>'),

    # A1 Andersen
    ("a1-andersen-tales", "ch-1"): ("pond", "1. The Ugly Duckling",
        '<ellipse cx="320" cy="265" rx="265" ry="52" fill="#0EA5E9" opacity="0.45"/>'
        + char_bird(175, 240, "#94A3B8", "#334155", 1.05)
        + char_bird(385, 228, "#FFFFFF", "#475569", 1.45)
        + char_bird(495, 238, "#FFFFFF", "#475569", 1.3)),

    ("a1-andersen-tales", "ch-2"): ("castle", "2. The Princess and the Pea",
        '<rect x="195" y="238" width="250" height="22" rx="6" fill="#92400E" stroke="#451A03" stroke-width="2.5"/>'
        '<rect x="205" y="216" width="230" height="20" rx="8" fill="#F472B6" stroke="#9D174D" stroke-width="2"/>'
        '<rect x="205" y="195" width="230" height="20" rx="8" fill="#60A5FA" stroke="#1E40AF" stroke-width="2"/>'
        '<rect x="205" y="174" width="230" height="20" rx="8" fill="#FBBF24" stroke="#B45309" stroke-width="2"/>'
        '<rect x="205" y="153" width="230" height="20" rx="8" fill="#A78BFA" stroke="#5B21B6" stroke-width="2"/>'
        '<circle cx="320" cy="238" r="8" fill="#22C55E" stroke="#14532D" stroke-width="2"/>'
        + char_girl(320, 125, "#F472B6", hood=False, s=0.8)),

    ("a1-andersen-tales", "ch-3"): ("castle", "3. The Emperor's New Clothes",
        '<path d="M292,155 L348,155 L354,238 L286,238 Z" fill="#FFFFFF" stroke="#94A3B8" stroke-width="2.5" stroke-dasharray="6 4"/>'
        '<circle cx="320" cy="130" r="20" fill="#FED7AA" stroke="#78350F" stroke-width="2.2"/>'
        '<path d="M298,114 L306,96 L320,108 L334,96 L342,114 Z" fill="#FACC15" stroke="#A16207" stroke-width="2"/>'
        + eye(313, 128, "#1E293B", 2.8) + eye(327, 128, "#1E293B", 2.8)
        + char_girl(165, 240, "#3B82F6", hood=False, s=0.85)),

    ("a1-andersen-tales", "ch-4"): ("meadow", "4. Thumbelina",
        '<path d="M320,295 C315,245 322,215 320,190" stroke="#16A34A" stroke-width="8" fill="none"/>'
        '<path d="M260,185 C270,150 315,155 320,190 C325,155 370,150 380,185 C365,215 275,215 260,185 Z" fill="#F472B6" stroke="#9D174D" stroke-width="2.5"/>'
        + char_girl(320, 155, "#FBCFE8", hood=False, s=0.75)
        + char_bird(485, 115, "#38BDF8", "#0369A1", 1.1)),

    ("a1-andersen-tales", "ch-5"): ("pond", "5. The Steadfast Tin Soldier",
        '<path d="M210,242 L430,242 L392,286 L248,286 Z" fill="#F8FAFC" stroke="#475569" stroke-width="2.8"/>'
        '<path d="M320,168 L368,242 L272,242 Z" fill="#E2E8F0" stroke="#475569" stroke-width="2.2"/>'
        '<rect x="306" y="176" width="28" height="44" rx="6" fill="#EF4444" stroke="#7F1D1D" stroke-width="2.2"/>'
        '<circle cx="320" cy="156" r="14" fill="#FED7AA" stroke="#78350F" stroke-width="2"/>'
        + eye(315, 154, "#1E293B", 2.2) + eye(325, 154, "#1E293B", 2.2)),

    # A2 Aesop's Fables (20)
    ("aesop-fables", "ch-1"): ("meadow", "1. The Tortoise and the Hare",
        '<path d="M50,285 L590,285" stroke="#F59E0B" stroke-width="6" stroke-dasharray="14 8"/>'
        + tree_organic(155, 195, 1.0)
        + char_tortoise(225, 255, 1.25)
        + char_rabbit(440, 232, 1.1)),

    ("aesop-fables", "ch-2"): ("sunset", "2. The Fox and the Grapes",
        tree_organic(445, 175, 1.25)
        + '<g fill="#7E22CE" stroke="#4C1D95" stroke-width="1.5"><circle cx="395" cy="162" r="8"/><circle cx="410" cy="162" r="8"/><circle cx="402" cy="175" r="8"/><circle cx="402" cy="187" r="7"/></g>'
        + char_fox(235, 230, 1.2)),

    ("aesop-fables", "ch-3"): ("forest", "3. The Boy Who Cried Wolf",
        '<path d="M140,255 C140,234 190,234 190,255 C190,270 140,270 140,255 Z" fill="#FFFFFF" stroke="#64748B" stroke-width="2.2"/><circle cx="192" cy="248" r="9" fill="#1E293B"/>'
        '<path d="M215,260 C215,239 265,239 265,260 C265,275 215,275 215,260 Z" fill="#FFFFFF" stroke="#64748B" stroke-width="2.2"/><circle cx="267" cy="253" r="9" fill="#1E293B"/>'
        + char_wolf(480, 230, 1.15)),

    ("aesop-fables", "ch-4"): ("forest", "4. The Lion and the Mouse",
        char_lion(245, 225, 1.3) + char_mouse(425, 250, 1.2)),

    ("aesop-fables", "ch-5"): ("sunset", "5. The Ant and the Grasshopper",
        '<g transform="translate(205,252)"><ellipse cx="-16" cy="4" rx="11" ry="8" fill="#1E293B"/><circle cx="0" cy="0" r="8" fill="#1E293B"/><circle cx="15" cy="-6" r="9" fill="#1E293B"/>' + eye(18, -8, "#FFFFFF", 2) + '</g>'
        '<g transform="translate(430,242)"><path d="M-28,4 C-16,-14 16,-14 28,2 C18,16 -18,16 -28,4 Z" fill="#22C55E" stroke="#14532D" stroke-width="2.4"/><path d="M-6,8 L-24,26 M10,8 L26,26" stroke="#14532D" stroke-width="3" stroke-linecap="round"/>' + eye(18, -2, "#1E293B", 2.5) + '</g>'),

    ("aesop-fables", "ch-6"): ("meadow", "6. The Crow and the Pitcher",
        '<path d="M285,280 C275,240 280,195 292,178 L348,178 C360,195 365,240 355,280 Z" fill="#D97706" stroke="#78350F" stroke-width="2.8"/>'
        '<path d="M288,225 L352,225 L350,275 L290,275 Z" fill="#38BDF8" opacity="0.7"/>'
        + char_bird(250, 145, "#1E293B", "#0F172A", 1.2)
        + '<circle cx="320" cy="170" r="6" fill="#64748B"/>'),

    ("aesop-fables", "ch-7"): ("pond", "7. The Dog and His Shadow",
        '<rect x="115" y="214" width="410" height="16" rx="6" fill="#92400E" stroke="#451A03" stroke-width="2.4"/>'
        '<g transform="translate(310,182)"><path d="M-26,12 C-26,-6 18,-6 18,12 C18,24 -26,24 -26,12 Z" fill="#D97706" stroke="#78350F" stroke-width="2.2"/><circle cx="22" cy="-4" r="14" fill="#D97706" stroke="#78350F" stroke-width="2.2"/>' + eye(26, -7, "#1E293B", 2.5) + '<ellipse cx="40" cy="3" rx="9" ry="5" fill="#EF4444"/></g>'
        '<ellipse cx="320" cy="272" rx="185" ry="28" fill="#0EA5E9" opacity="0.45"/>'),

    ("aesop-fables", "ch-8"): ("sunset", "8. The Town Mouse and the Country Mouse",
        '<rect x="85" y="130" width="115" height="130" rx="6" fill="#64748B" stroke="#1E293B" stroke-width="2.8"/>'
        + char_mouse(255, 245, 1.2) + char_mouse(405, 245, 1.2)
        + '<polygon points="315,245 348,245 348,266 315,266" fill="#FACC15" stroke="#A16207" stroke-width="2"/>'),

    ("aesop-fables", "ch-9"): ("meadow", "9. The Goose with the Golden Eggs",
        char_bird(265, 232, "#FFFFFF", "#475569", 1.45)
        + '<ellipse cx="415" cy="252" rx="22" ry="28" fill="#FACC15" stroke="#A16207" stroke-width="2.8"/>'
        '<ellipse cx="470" cy="256" rx="19" ry="24" fill="#FDE047" stroke="#A16207" stroke-width="2.5"/>'),

    ("aesop-fables", "ch-10"): ("meadow", "10. The Wind and the Sun",
        '<path d="M75,115 C120,95 165,130 220,115 C265,105 295,120 315,115" stroke="#38BDF8" stroke-width="6" fill="none" stroke-linecap="round"/>'
        '<path d="M95,142 C140,125 185,155 245,142" stroke="#7DD3FC" stroke-width="5" fill="none" stroke-linecap="round"/>'
        '<path d="M290,205 L350,205 L360,275 L280,275 Z" fill="#B45309" stroke="#451A03" stroke-width="2.5"/>'
        '<circle cx="320" cy="185" r="16" fill="#FED7AA" stroke="#78350F" stroke-width="2.2"/>'
        + eye(315, 183, "#1E293B", 2.2) + eye(325, 183, "#1E293B", 2.2)),

    ("aesop-fables", "ch-11"): ("night", "11. Belling the Cat",
        '<g transform="translate(235,222)"><path d="M-20,-16 C-26,-34 -10,-36 -4,-20 C0,-22 4,-22 8,-20 C14,-36 28,-34 22,-16 C28,0 20,16 0,16 C-20,16 -28,0 -20,-16 Z" fill="#FB923C" stroke="#7C2D12" stroke-width="2.4"/>' + eye(-7, -6, "#1E293B", 3) + eye(8, -6, "#1E293B", 3) + '<circle cx="0" cy="2" r="3" fill="#F472B6"/></g>'
        '<circle cx="235" cy="245" r="9" fill="#FACC15" stroke="#A16207" stroke-width="2"/>'
        + char_mouse(425, 250, 1.15) + char_mouse(485, 252, 1.05)),

    ("aesop-fables", "ch-12"): ("forest", "12. The Fox and the Crow",
        tree_organic(235, 185, 1.2)
        + char_bird(245, 125, "#1E293B", "#0F172A", 1.15)
        + '<polygon points="274,132 294,132 284,146" fill="#FACC15" stroke="#A16207" stroke-width="1.5"/>'
        + char_fox(430, 232, 1.15)),

    ("aesop-fables", "ch-13"): ("meadow", "13. The Milkmaid and Her Pail",
        char_girl(320, 222, "#EC4899", hood=False, s=1.2)
        + '<rect x="300" y="138" width="40" height="28" rx="5" fill="#CBD5E1" stroke="#334155" stroke-width="2.4"/>'),

    ("aesop-fables", "ch-14"): ("sunset", "14. The Bundle of Sticks",
        '<g transform="translate(320,235) rotate(-8)">'
        '<rect x="-95" y="-16" width="190" height="11" rx="5" fill="#92400E" stroke="#451A03" stroke-width="2"/>'
        '<rect x="-95" y="-3" width="190" height="11" rx="5" fill="#B45309" stroke="#451A03" stroke-width="2"/>'
        '<rect x="-95" y="10" width="190" height="11" rx="5" fill="#78350F" stroke="#451A03" stroke-width="2"/>'
        '<rect x="-10" y="-22" width="20" height="48" rx="4" fill="#EF4444" stroke="#7F1D1D" stroke-width="2"/></g>'),

    ("aesop-fables", "ch-15"): ("forest", "15. The Wolf in Sheep's Clothing",
        '<path d="M180,252 C180,228 240,228 240,252 C240,268 180,268 180,252 Z" fill="#FFFFFF" stroke="#64748B" stroke-width="2.2"/>'
        '<path d="M335,248 C335,216 420,216 420,248 C420,270 335,270 335,248 Z" fill="#F8FAFC" stroke="#475569" stroke-width="2.8"/>'
        + char_wolf(405, 225, 0.9)),

    ("aesop-fables", "ch-16"): ("meadow", "16. The Fox and the Stork",
        char_fox(205, 232, 1.15)
        + '<ellipse cx="315" cy="264" rx="34" ry="9" fill="#CBD5E1" stroke="#475569" stroke-width="2"/>'
        + '<g transform="translate(445,215)"><path d="M-16,12 C-16,-14 16,-14 16,12 C16,32 -16,32 -16,12 Z" fill="#FFFFFF" stroke="#475569" stroke-width="2.4"/><circle cx="-4" cy="-18" r="11" fill="#FFFFFF" stroke="#475569" stroke-width="2.2"/><polygon points="-14,-20 -44,-14 -14,-10" fill="#F97316"/>' + eye(-7, -20, "#1E293B", 2.2) + '</g>'),

    ("aesop-fables", "ch-17"): ("pond", "17. The Frogs Who Wanted a King",
        '<ellipse cx="320" cy="262" rx="250" ry="45" fill="#0EA5E9" opacity="0.45"/>'
        '<rect x="220" y="240" width="180" height="28" rx="12" fill="#92400E" stroke="#451A03" stroke-width="2.5"/>'
        '<g transform="translate(270,226)"><ellipse cx="0" cy="0" rx="16" ry="12" fill="#22C55E" stroke="#14532D" stroke-width="2"/>' + eye(-6, -8, "#1E293B", 2.6) + eye(6, -8, "#1E293B", 2.6) + '</g>'
        '<g transform="translate(345,226)"><ellipse cx="0" cy="0" rx="16" ry="12" fill="#16A34A" stroke="#14532D" stroke-width="2"/>' + eye(-6, -8, "#1E293B", 2.6) + eye(6, -8, "#1E293B", 2.6) + '</g>'),

    ("aesop-fables", "ch-18"): ("forest", "18. The Bear and the Two Travelers",
        tree_organic(190, 195, 1.25)
        + '<g transform="translate(425,222)"><path d="M-24,18 C-30,38 -20,52 0,52 C22,52 30,38 24,18 Z" fill="#92400E" stroke="#451A03" stroke-width="2.5"/><circle cx="-16" cy="-22" r="8" fill="#78350F"/><circle cx="16" cy="-22" r="8" fill="#78350F"/><circle cx="0" cy="-6" r="22" fill="#78350F" stroke="#451A03" stroke-width="2.5"/>' + eye(-7, -10, "#1E293B", 2.6) + eye(7, -10, "#1E293B", 2.6) + '</g>'),

    ("aesop-fables", "ch-19"): ("castle", "19. The Peacock and Juno",
        '<g transform="translate(320,220)"><ellipse cx="0" cy="-25" rx="78" ry="52" fill="#0D9488" stroke="#134E4A" stroke-width="2.8"/><circle cx="-36" cy="-42" r="8" fill="#FACC15"/><circle cx="0" cy="-54" r="8" fill="#FACC15"/><circle cx="36" cy="-42" r="8" fill="#FACC15"/>' + char_bird(0, 15, "#1D4ED8", "#1E3A8A", 1.1) + '</g>'),

    ("aesop-fables", "ch-20"): ("meadow", "20. The Donkey in the Lion's Skin",
        '<g transform="translate(320,232)"><path d="M-34,12 C-34,-8 30,-8 30,12 C30,28 -34,28 -34,12 Z" fill="#F59E0B" stroke="#78350F" stroke-width="2.5"/><ellipse cx="-32" cy="-30" rx="5" ry="15" fill="#94A3B8" stroke="#334155" stroke-width="2"/><ellipse cx="-20" cy="-30" rx="5" ry="15" fill="#94A3B8" stroke="#334155" stroke-width="2"/><circle cx="-26" cy="-8" r="16" fill="#94A3B8" stroke="#334155" stroke-width="2.5"/>' + eye(-30, -10, "#1E293B", 2.4) + '</g>'),

    # A2 Peter Rabbit
    ("a2-peter-rabbit", "ch-1"): ("meadow", "1. The Tale of Peter Rabbit",
        '<rect x="75" y="175" width="490" height="12" fill="#92400E"/><rect x="140" y="150" width="12" height="105" fill="#92400E"/><rect x="490" y="150" width="12" height="105" fill="#92400E"/>'
        + char_rabbit(300, 224, 1.3, blue_jacket=True)
        + '<polygon points="410,245 430,245 420,275" fill="#F97316"/><polygon points="455,245 475,245 465,275" fill="#F97316"/>'),

    ("a2-peter-rabbit", "ch-2"): ("meadow", "2. The Tale of Benjamin Bunny",
        char_rabbit(240, 228, 1.2, blue_jacket=True) + char_rabbit(365, 228, 1.15, blue_jacket=False)
        + '<circle cx="465" cy="252" r="14" fill="#C084FC" stroke="#6B21A8" stroke-width="2"/>'),

    ("a2-peter-rabbit", "ch-3"): ("forest", "3. The Tale of Jemima Puddle-Duck",
        char_bird(235, 232, "#FFFFFF", "#475569", 1.45)
        + '<path d="M254,196 L284,196 L276,174 L262,174 Z" fill="#EC4899" stroke="#831843" stroke-width="2"/>'
        + char_fox(445, 230, 1.15)),

    ("a2-peter-rabbit", "ch-4"): ("sunset", "4. The Tale of Mrs. Tiggy-Winkle",
        '<g transform="translate(265,232)"><path d="M-36,12 C-36,-18 28,-18 28,12 C28,28 -36,28 -36,12 Z" fill="#78350F" stroke="#451A03" stroke-width="2.5"/><circle cx="18" cy="12" r="16" fill="#FED7AA" stroke="#78350F" stroke-width="2"/>' + eye(22, 10, "#1E293B", 2.2) + '</g>'
        '<rect x="385" y="215" width="75" height="45" rx="6" fill="#CBD5E1" stroke="#475569" stroke-width="2.5"/>'),
}


def main():
    count = 0
    for (book_id, ch_id), (pal, title, body) in SCENES.items():
        out_dir = IMG_ROOT / book_id
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / f"{ch_id}.svg").write_text(scene_wrap(pal, title, body), encoding="utf-8")
        count += 1
    print(f"Regenerated {count} organic cartoon SVG illustrations.")


if __name__ == "__main__":
    main()
