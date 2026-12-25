"""Prints the receipt: every picture on this profile comes from here. Standard library only.

    python print.py            today's receipt, last project read from the GitHub API
    python print.py --offline  the same without the network
"""
import datetime, json, os, re, sys, urllib.request

FIRST_BILL = datetime.date(2026, 12, 25)
INK, RED, PAPER, EDGE, FAINT = '#2f2685', '#c0392b', '#f1ede1', '#e7e2d3', '#d3cdba'
MONO = 'Lucida Console,Menlo,monospace'
ITEMS = [('bill', 'ringd', '56 B/player', 'ringd'), ('train', 'RideInstead', '668 KB', 'rideinstead'), ('camera', 'Imou camera', 'RAM only', 'imou'),
         ('patch', 'TC100 fixes', '12 patches', 'tc100'), ('weight', 'ModernGym', 'no telemetry', 'moderngym'), ('apple', 'Morsel', 'all free', 'morsel')]
ICONS = {k: v.split() for k, v in {
    'bill': '.#####. .#...#. .#####. .#..##. .#####. .#####. .#.#.#.',
    'train': '.#####. #.....# #.....# ####### #.###.# ####### .#...#.',
    'camera': '..###.. ####### ##...## #..#..# ##...## ####### .......',
    'patch': '..###.. ..#.#.. ####### #.#.#.# ####### ..#.#.. ..###..',
    'weight': '....... #.....# ##...## ####### ##...## #.....# .......',
    'apple': '...##.. ...#... .##.##. ####### ####### .#####. ..#.#..',
    'total': '..#.... ####### #.#.... ####### ....#.# ####### ....#..',
    'clock': '..###.. .#...#. #..#..# #..##.# #.....# .#...#. ..###..',
    'heart': '.##.##. ####### ####### .#####. ..###.. ...#...'}.items()}
FONT = {'A': [14, 17, 17, 31, 17, 17, 17],
 'B': [30, 17, 17, 30, 17, 17, 30],
 'C': [14, 17, 16, 16, 16, 17, 14],
 'D': [30, 17, 17, 17, 17, 17, 30],
 'E': [31, 16, 16, 30, 16, 16, 31],
 'F': [31, 16, 16, 30, 16, 16, 16],
 'G': [14, 17, 16, 23, 17, 17, 15],
 'H': [17, 17, 17, 31, 17, 17, 17],
 'I': [14, 4, 4, 4, 4, 4, 14],
 'J': [7, 2, 2, 2, 2, 18, 12],
 'K': [17, 18, 20, 24, 20, 18, 17],
 'L': [16, 16, 16, 16, 16, 16, 31],
 'M': [17, 27, 21, 21, 17, 17, 17],
 'N': [17, 25, 21, 19, 17, 17, 17],
 'O': [14, 17, 17, 17, 17, 17, 14],
 'P': [30, 17, 17, 30, 16, 16, 16],
 'Q': [14, 17, 17, 17, 21, 18, 13],
 'R': [30, 17, 17, 30, 20, 18, 17],
 'S': [15, 16, 16, 14, 1, 1, 30],
 'T': [31, 4, 4, 4, 4, 4, 4],
 'U': [17, 17, 17, 17, 17, 17, 14],
 'V': [17, 17, 17, 17, 17, 10, 4],
 'W': [17, 17, 17, 21, 21, 27, 17],
 'X': [17, 17, 10, 4, 10, 17, 17],
 'Y': [17, 17, 10, 4, 4, 4, 4],
 'Z': [31, 1, 2, 4, 8, 16, 31],
 '0': [14, 17, 19, 21, 25, 17, 14],
 '1': [4, 12, 4, 4, 4, 4, 14],
 '2': [14, 17, 1, 2, 4, 8, 31],
 '3': [30, 1, 1, 14, 1, 1, 30],
 '4': [2, 6, 10, 18, 31, 2, 2],
 '5': [31, 16, 30, 1, 1, 17, 14],
 '6': [6, 8, 16, 30, 17, 17, 14],
 '7': [31, 1, 2, 4, 8, 8, 8],
 '8': [14, 17, 17, 14, 17, 17, 14],
 '9': [14, 17, 17, 15, 1, 2, 12],
 '!': [4, 4, 4, 4, 4, 0, 4],
 '#': [10, 10, 31, 10, 31, 10, 10],
 '.': [0, 0, 0, 0, 0, 12, 12],
 '%': [25, 26, 2, 4, 8, 11, 19],
 '_': [0, 0, 0, 0, 0, 0, 31],
 '-': [0, 0, 0, 31, 0, 0, 0],
 '$': [4, 15, 20, 14, 5, 30, 4],
 ':': [0, 12, 12, 0, 12, 12, 0],
 ',': [0, 0, 0, 0, 12, 4, 8],
 '/': [0, 1, 2, 4, 8, 16, 0]}
CODE128 = '212222 222122 222221 121223 121322 131222 122213 122312 132212 221213 221312 231212 112232 122132 122231 113222 123122 123221 223211 221132 221231 213212 223112 312131 311222 321122 321221 312212 322112 322211 212123 212321 232121 111323 131123 131321 112313 132113 132311 211313 231113 231311 112133 112331 132131 113123 113321 133121 313121 211331 231131 213113 213311 213131 311123 311321 331121 312113 312311 332111 314111 221411 431111 111224 111422 121124 121421 141122 141221 112214 112412 122114 122411 142112 142211 241211 221114 413111 241112 134111 111242 121142 121241 114212 124112 124211 411212 421112 421211 212141 214121 412121 111143 111341 131141 114113 114311 411113 411311 113141 114131 311141 411131 211412 211214 211232 2331112'.split()


def last_project():
    """The public repo pushed to most recently. Whatever comes back is cut down to letters, digits and dashes."""
    if '--offline' in sys.argv:
        return 'imou-sd-jailbreak'
    r = urllib.request.Request('https://api.github.com/users/alecspw/repos?sort=pushed&per_page=20', headers={'User-Agent': 'receipt'})
    if os.environ.get('GITHUB_TOKEN'):
        r.add_header('Authorization', 'Bearer ' + os.environ['GITHUB_TOKEN'])
    with urllib.request.urlopen(r, timeout=20) as f:
        repos = json.loads(f.read(4 << 20))
    names = [p['name'] for p in repos if not p['private'] and p['name'] not in ('alecspw', 'alecspw.github.io') and not p['name'].endswith('-timetable')]
    name = re.sub(r'[^A-Za-z0-9-]', '', names[0])[:23].strip('-')
    if not name:
        raise SystemExit('no usable project name')
    return name


def activity():
    """Public numbers only: contributions per day and pull requests. None if GitHub does not answer; yesterday's stats then stay up."""
    token = os.environ.get('GITHUB_TOKEN')
    if not token or '--offline' in sys.argv:
        return None
    ask = ('{user(login:"alecspw"){pullRequests(first:100,orderBy:{field:CREATED_AT,direction:DESC}){nodes{state repository{isPrivate}}}'
           'contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}')
    r = urllib.request.Request('https://api.github.com/graphql', json.dumps({'query': ask}).encode(), {'User-Agent': 'receipt', 'Authorization': 'Bearer ' + token})
    try:
        with urllib.request.urlopen(r, timeout=20) as f:
            user = json.loads(f.read(4 << 20))['data']['user']
        year = user['contributionsCollection']['contributionCalendar']
        days = [(datetime.date.fromisoformat(d['date']), int(d['contributionCount'])) for w in year['weeks'] for d in w['contributionDays']]
        states = [p['state'] for p in user['pullRequests']['nodes'] if not p['repository']['isPrivate']]
        return int(year['totalContributions']), days[-42:], states.count('OPEN'), states.count('MERGED')
    except (OSError, ValueError, KeyError, TypeError) as e:
        print('no stats today:', type(e).__name__)
        return None


def num(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.')


def wide(s, p):
    return (len(s) * 6 - 1) * p


def dots(s, x, y, p, fill=INK, k=.94, at='l', attr=''):
    x -= {'l': 0, 'c': wide(s, p) / 2, 'r': wide(s, p)}[at]
    d = ''.join(f'M{num(x + (i * 6 + b + .5) * p)} {num(y + (r + .5) * p)}h0' for i, c in enumerate(s)
                for r, row in enumerate(FONT.get(c, [0] * 7)) for b in range(5) if row >> (4 - b) & 1)
    return f'<path {attr} d="{d}" stroke="{fill}" stroke-width="{num(p * k)}" stroke-linecap="round"/>'


def bitmap(rows, x, y, p, col):
    d = ''.join(f'M{num(x + (c + .5) * p)} {num(y + (r + .5) * p)}h0' for r, t in enumerate(rows) for c, v in enumerate(t) if v == '#')
    return f'<path d="{d}" stroke="{col}" stroke-width="{num(p * .94)}" stroke-linecap="round"/>'


def leader(a, b, y, w, ink=INK):
    return f'<path d="M{num(a)} {num(y)}H{num(b)}" stroke="{ink}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="0 {num(w * 3.4)}"/>' if b - a > 8 else ''


def bars(t, x, y, w, h):
    """Code 128 B. It scans."""
    v = [ord(c) - 32 for c in t]
    v = [104, *v, (104 + sum((i + 1) * a for i, a in enumerate(v))) % 103, 106]
    m = [int(k) for a in v for k in CODE128[a]]
    u, d = w / sum(m), ''
    for i, k in enumerate(m):
        if i % 2 == 0:
            d += f'M{x:.2f} {y}h{k * u:.2f}v{h}h-{k * u:.2f}z'
        x += k * u
    return f'<path fill="{INK}" d="{d}"/>'


def text(s, x, y, size, bold=False, fill=INK, at='l', attr=''):
    """Typewriter print, in the same system font ringd uses."""
    s = s.replace('&', '&amp;').replace('<', '&lt;')
    anchor = {'l': '', 'c': ' text-anchor="middle"', 'r': ' text-anchor="end"'}[at]
    return f'<text x="{num(x)}" y="{num(y)}" font-size="{num(size)}" fill="{fill}"{anchor}{" font-weight=" + chr(34) + "700" + chr(34) if bold else ""} {attr}>{s}</text>'


def long(s, size):
    return len(s) * size * .6025


def icon(name, x, y, p, fill=INK):
    return bitmap(ICONS[name], x, y, p, fill)


def save(name, box, title, css, body, width=0):
    x, y, w, h = box
    k = (width or w) / w  # drawn in whole pixels, so the slices meet without a line between them
    css = f'text{{font-family:{MONO};white-space:pre}}' + css + '@media (prefers-reduced-motion:reduce){*{animation:none!important}.gone{opacity:0}}'
    if width:
        body = f'<g transform="scale({k}) translate({-x} {-y})">{body}</g>'
        x, y, w, h = 0, 0, width, round(h * k)
    with open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf8', newline='\n') as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{w}" height="{h}" preserveAspectRatio="none" fill="none" role="img" aria-label="{title}"><title>{title}</title><style>{css}</style>{body}</svg>\n')


def sheet(w, h, u, ruled=0):
    """Tractor paper with ruled lines. u is the width of the strip with the holes, the pitch of the holes and, unless told otherwise, of the lines."""
    ruled = ruled or u
    hole = ''.join(f'M{num(x)} {num(y)}h0' for x in (u / 2, w - u / 2) for y in [u / 2 + i * u for i in range(int(h / u) + 1)])
    rule = ''.join(f'M{u} {num(i * ruled - u / 48)}H{w - u}' for i in range(1, int(h / ruled) + 1))
    return (f'<rect width="{w}" height="{h}" fill="{EDGE}"/><path d="{rule}" stroke="#b2a27c" stroke-opacity=".14" stroke-width="{num(u / 24)}"/>'
            f'<path d="{hole}" stroke="#16120f" stroke-width="{num(u * .375)}" stroke-linecap="round"/>'
            f'<path d="M{u} 0V{h}M{w - u} 0V{h}" stroke="#3c3228" stroke-opacity=".35" stroke-width="{num(u / 24)}" stroke-dasharray="{num(u / 8)} {num(u / 8)}"/>')


# ---------------------------------------------------------------- the printer, in ringd's own units: 390 wide, 24 to a hole

GRAD = ('<defs><linearGradient id="sh" x2="0" y2="1"><stop stop-opacity="0"/><stop offset="1" stop-opacity=".42"/></linearGradient>'
        '<linearGradient id="to" x2="0" y2="1"><stop stop-color="#d8cca9"/><stop offset="1" stop-color="#e5dbbf"/></linearGradient>'
        '<linearGradient id="fr" x2="0" y2="1"><stop stop-color="#c9bb97"/><stop offset="1" stop-color="#b3a37e"/></linearGradient></defs>')
REAR = '<path d="M30 20h330l8 28H22z" fill="#8f805f"/><path d="M22 48h346v12H22z" fill="#2a2119"/>'


def machine(bill):
    well = 'fill="#5a4636" stroke="#2f241b" stroke-width="2"/>'
    return ('<rect x="24" y="36" width="342" height="24" fill="url(#sh)"/><path d="M0 96L10 60H380L390 96z" fill="url(#to)"/><path d="M10 60H380" stroke="#2a2119" stroke-width="2"/>'
            '<path d="M0 96H390V168H0z" fill="url(#fr)"/><path d="M0 96H390" stroke="#f3ead0" stroke-width="2"/><path d="M0 96L10 60M390 96L380 60" stroke="#8f805f" stroke-width="2"/>'
            f'<rect x="12" y="104" width="80" height="44" rx="6" {well}<rect x="298" y="104" width="80" height="44" rx="6" {well}<rect x="100" y="104" width="190" height="60" rx="8" {well}'
            '<rect x="16" y="108" width="72" height="36" rx="4" fill="#2a2b23"/>' + text('Printing', 52, 130.5, 13, fill='#c9cdb4', at='c', attr='class="on"') + text('Ready', 52, 130.5, 13, fill='#c9cdb4', at='c', attr='class="off"')
            + '<rect x="302" y="114" width="72" height="36" rx="6" fill="#44362b"/><rect x="302" y="112" width="72" height="36" rx="6" fill="#b2a27c"/><rect x="302" y="108" width="72" height="36" rx="6" fill="#e2d7ba"/>'
            + text('Feed', 338, 131, 14, True, '#44362b', 'c') + '<circle class="led" cx="116" cy="118" r="4" fill="#8b7ee8" stroke="#2f241b" stroke-width="1.5"/><circle cx="114.8" cy="116.8" r="1.3" fill="#fff" opacity=".55"/>'
            + text('online', 128, 122, 12, fill='#cdbf9b') + text('Bill No.', 116, 153, 11, fill='#cdbf9b') + '<rect x="172" y="141" width="44" height="17" rx="3" fill="#2a2b23" stroke="#2f241b" stroke-width="1.5"/>'
            + text(bill, 194, 153.5, 12, fill='#c9cdb4', at='c') + '<rect y="168" width="390" height="8" fill="#5a3e2a"/><path d="M0 172h390M0 175h390" stroke="#44301f"/>')


def lights(x, y):
    """The holiday lights from ringd. They come down after 2 January, there and here."""
    bulb, spans, out, n = 'M-2.4 3C-5 7-4.4 12 0 14.5C4.4 12 5 7 2.4 3Z', (0, 74, 147, 220, 294), '', 0
    for a, b in zip(spans, spans[1:]):
        for t, dy, r in ((.2, 12, 10), (.5, 16, 0), (.8, 12, -10)):
            off, on = (('#b8483a', '#f0654c'), ('#c08d2c', '#f5b53a'), ('#3f7f52', '#4db56a'), ('#3f64a8', '#5c95f0'))[n % 4]
            out += (f'<g transform="translate({num(a + (b - a) * t)} {dy}) rotate({r})"><path d="M-2-1h4v4h-4z" fill="#2d4a35"/><path d="{bulb}" fill="{off}"/>'
                    f'<g class="lit" style="animation-delay:-{n % 4 * 1.5}s"><circle cy="8.5" r="9" fill="{on}" opacity=".22"/><path d="{bulb}" fill="{on}"/></g><path d="M-1.8 6.2Q-2.6 8.6-1.4 10.6" stroke="#fff" stroke-opacity=".6" stroke-width="1.1" stroke-linecap="round"/></g>')
            n += 1
    return f'<g transform="translate({x} {y})"><path d="M0 5Q37 27 74 5Q110.5 27 147 5Q183.5 27 220 5Q257 27 294 5" stroke="#2d4a35" stroke-width="1.4"/>{out}</g>'


def logo(word, x, y, w):
    """Big dots, each one inked a little differently."""
    p, d = w / ((len(word) * 6 - 1)), ''
    for i, c in enumerate(word):
        for r, row in enumerate(FONT[c]):
            for b in range(5):
                if row >> (4 - b) & 1:
                    wet = (i * 7 + r * 5 + b * 3 + r * b) % 6 / 5
                    d += f'<circle cx="{num(x + (i * 6 + b + .5) * p)}" cy="{num(y + (r + .5) * p)}" r="{num(p * (.41 + wet * .05))}" opacity="{num(.82 + wet * .15)}"/>'
    return f'<g fill="{INK}">{d}</g>'


def receipt(bill, today, last, phone):
    """One tall scene, cut into slices so each line can be a link. Every slice prints its own line, because
    slices are separate pictures and never load at the same moment: anything moving across a cut would tear.
    The cuts fall on the ruled lines of the paper, every 20, so a seam looks like one of them."""
    items = []  # (top, drawing)
    add = lambda y, d: items.append((y, d))
    big, small, note, L, R = (18, 14.5, 13, 58, 332) if phone else (17, 13, 12, 60, 330)
    box = lambda y, h: f'<rect x="52" y="{y}" width="286" height="{h}" rx="2" stroke="{INK}" stroke-width="1.6" stroke-dasharray="4.8 3.2"/>'

    def line(y, name, label, value, ink=INK):
        x = L + 22
        add(y, icon(name, L, y + 13, 2, ink) + text(label, x, y + 26, big, True, ink)
            + leader(x + long(label, big) + 12, R - 4 - long(value, small) - 7, y + 25, 1.7, ink) + text(value, R - 4, y + 25, small, fill=ink, at='r'))

    if today.month == 12 or (today.month, today.day) <= (1, 2):
        add(17, lights(48, 17))
    add(48, f'<path d="M48 48H342" stroke="{FAINT}" stroke-dasharray="4 4"/>')
    add(60, logo('ALECS', L, 62, R - L))
    add(136, text('Small, fast software', 195, 146, note, at='c') + text('that trusts no input', 195, 162, note, at='c'))
    add(178, text(f'Bill #{bill}', L, 189, small) + text(today.strftime('%d/%m/%Y'), R, 189, small, at='r'))
    add(208, f'<path d="M{L} 208H{R}" stroke="#808080" stroke-opacity=".7" stroke-width="2" stroke-dasharray="4 4"/>')
    add(220, f'<rect x="52" y="220" width="286" height="40" rx="2" fill="{INK}"/>')
    for i, (name, label, value, _) in enumerate(ITEMS):
        line(220 + 40 * i, name, label, value, PAPER if i == 0 else INK)
    add(470, f'<path d="M{L} 471H{R}" stroke="#808080" stroke-opacity=".7" stroke-width="2" stroke-dasharray="4 4"/>')
    for i, (a, b) in enumerate((('Make it', 'small'), ('Try to', 'break it'), ('Give it', 'away'))):
        x = L + i * 94
        add(484, f'<rect x="{x + 1}" y="485" width="22" height="22" stroke="{INK}" stroke-width="2"/>' + text(str(i + 1), x + 12, 500.7, 13, True, at='c') + text(a, x, 526, note) + text(b, x, 542, note))
    add(560, box(560, 40)), line(560, 'total', 'Total', '$0.00')
    label = 'Last worked on'
    x = 195 - (long(label, note) + 22) / 2
    add(614, box(614, 50) + icon('clock', x, 620, 2) + text(label, x + 22, 633, note) + text(last, 195, 653, 14, True, at='c'))
    x = 195 - long('made with    by alecs', note) / 2
    add(678, text('made with', x, 689, note) + icon('heart', x + long('made with ', note), 679.5, 1.7) + text('by alecs', x + long('made with    ', note), 689, note))

    slot, H = 726, 842
    glow = '.lit{animation:t 6s infinite ease-in-out}@keyframes t{0%,100%{opacity:1}50%{opacity:0}}'
    mach = ('.j{animation:j .1s .1s 15 steps(2)}@keyframes j{50%{transform:translate(.4px,.3px)}}.led{animation:l .2s .1s 8 steps(2)}@keyframes l{50%{opacity:.25}}'
            '.on{opacity:0;animation:a 1.7s both step-end}@keyframes a{0%{opacity:1}100%{opacity:0}}.off{animation:o 1.7s both step-end}@keyframes o{0%{opacity:0}100%{opacity:1}}')
    X, W, width = (0, 390, 1170) if phone else (-87, 564, 846)
    board = (f'<defs><linearGradient id="b" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="{H}"><stop stop-color="#34302b"/><stop offset="1" stop-color="#221e1b"/></linearGradient>'
             '<radialGradient id="q" gradientUnits="userSpaceOnUse" cx="195" cy="0" r="400"><stop stop-color="#fff4cd" stop-opacity=".08"/><stop offset=".7" stop-color="#fff4cd" stop-opacity="0"/></radialGradient>'
             '<pattern id="g" x="3" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="12" cy="13.2" r="3.4" fill="#000" opacity=".35"/><circle cx="12" cy="12" r="3.2" fill="#12100e"/></pattern></defs>'
             + ''.join(f'<path d="M{X - 9}-9h{W + 18}v{H + 18}h-{W + 18}z" fill="url(#{k})"/>' for k in 'bgq'))
    ring = f'<circle cx="236" cy="172" r="39" stroke="#b2a27c" stroke-opacity=".19" stroke-width="8"/>'
    cuts = [0] + [220 + 40 * i for i in range(len(ITEMS) + 1)] + [H]
    names = ['top', *(i[3] for i in ITEMS), 'printer']
    titles = ['ALECS. Small, fast software that trusts no input.', *(f'{i[1]}: {i[2]}' for i in ITEMS), f'Make it small, try to break it, give it away. Total $0.00. Last worked on {last}.']
    for k, name in enumerate(names):
        a, b, foot = cuts[k], cuts[k + 1], k == len(names) - 1
        ink = ''.join(d for y, d in items if a <= y < b)
        if k == 0:
            way, late, long_, n, extra = f'translateY(-{b}px)', .1, .4, 11, glow
        elif foot:
            way, late, long_, n, extra = f'translateY(-{b - a}px)', 1.1, .55, 19, mach
        else:
            way, late, long_, n, extra = 'translateX(-300px)', .4 + k * .1, .2, 12, ''
        css = f'.w{{animation:w {long_}s {round(late, 2)}s both steps({n})}}@keyframes w{{0%{{transform:{way}}}}}' + extra
        paper = (f'<clipPath id="w"><rect class="w" x="45" y="{a}" width="300" height="{b - a}"/></clipPath><g transform="translate(24)">{sheet(342, 790, 24, 20)}</g>'
                 + (ring if k == 0 else '') + f'<g clip-path="url(#w)">{ink}</g>')
        if foot:
            place = f'<g transform="translate(0 {slot - 60})">'
            paper = f'<clipPath id="s"><path d="M0 0h390v{slot}H0z"/></clipPath>{GRAD}{place}{REAR}</g><g clip-path="url(#s)">{paper}</g>{place}<g class="j">{machine(bill)}</g></g>'
        save(('phone-' if phone else '') + 'receipt-' + name, (X, a, W, b - a), titles[k], css, board + paper, width)


# ---------------------------------------------------------------- the strips

def strip(name, h, title, css, body, phone):
    w = 390 if phone else 846
    save(('phone-' if phone else '') + name, (0, 0, w, h), title, css, sheet(w, h, 24 if phone else 36) + body)


def ringd(phone):
    t = 9
    X, Y, P, cols, gap = (51, 88, 9, 32, 10) if phone else (65, 106, 11.2, 64, 13)
    at = lambda i: f'M{num(X + (i % cols + .5) * P)} {Y + i // cols * gap}h0'
    rows, group = 256 // cols, {}
    for i in range(56, 256):
        group.setdefault((i % cols // 4, i // cols), []).append(at(i))
    gone = ''.join(f'<path class="h gone" d="{"".join(d)}" stroke="{RED}" style="animation-delay:{(rows - 1 - r) * 1.28 / rows + q * .02 - t:.2f}s"/>' for (q, r), d in group.items())
    if phone:
        head = text('One player', X, 42, 18, True)
        before = head + text('256 bytes, 4 cache lines', X, 64, 14.5)
        after = head + text('56 bytes, 1 cache line', X, 64, 14.5) + text('56 used', X, 128, 14.5) + text('8 free', 339, 128, 14.5, fill='#6d6658', at='r')
    else:
        labels, c = '', 0
        for n, k in [('id', 8), ('name', 16), ('score', 8), ('days', 8), ('streak', 8), ('history', 8)]:
            x = X + c * P
            labels += f'<path d="M{num(x + 1)} {Y + 14}v7h{num(k * P - 4)}v-7" stroke="{INK}" stroke-width="2"/>' + text(n, x + 1, Y + 42, 17)
            c += k
        labels += text('free', X + 56 * P + 6, Y + 42, 17, fill='#6d6658')
        head = lambda v: text('One player', X, 64, 25.5, True) + text(v, 781, 63, 19.5, at='r')
        before, after = head('256 bytes, 4 cache lines'), head('56 bytes, 1 cache line') + labels
    css = (f'.h{{animation:h {t}s infinite both step-end}}@keyframes h{{0%{{opacity:1}}17%{{opacity:0}}97%{{opacity:1}}}}.w{{opacity:0;animation:w {t}s infinite step-end}}@keyframes w{{0%{{opacity:1}}29%{{opacity:0}}97%{{opacity:1}}}}'
           f'.n{{animation:n {t}s infinite step-end}}@keyframes n{{0%{{opacity:0}}31%{{opacity:1}}97%{{opacity:0}}}}')
    strip('ringd', 192 if phone else 180, 'One ringd player used to take 256 bytes. Now it takes 56 and fits in one 64-byte cache line.', css,
          f'<g class="w">{before}</g><g class="n">{after}</g><g stroke-width="{7.4 if phone else 9}" stroke-linecap="round"><path d="{"".join(map(at, range(64)))}" stroke="{FAINT}"/><path d="{"".join(map(at, range(56)))}" stroke="{INK}"/>{gone}</g>', phone)


def ride(phone):
    t = 8
    plane = ['...#.......', '...##......', '#...##.....', '##..######.', '###########', '##..######.', '#...##.....', '...##......', '...#.......']
    w = '#############.'
    train = [w * 2 + '###########....', w * 2 + '#############..', '#..#..#..#..#.' * 2 + '#..#..#..#...#.', '#..#..#..#..#.' * 2 + '#..#..#..#....#',
             w * 2 + '###############', w * 2 + '###############', '.##.......##..' * 2 + '.##........##..']
    if phone:
        W, H, L, R, py, pp, rail, tp, lab, u = 390, 216, 51, 339, 78, 3.4, 172, 3.6, 14.5, 24
        head = text('See the train before', L, 42, 18, True) + text('you book the flight', L, 64, 18, True)
    else:
        W, H, L, R, py, pp, rail, tp, lab, u = 846, 252, 65, 781, 82, 4.6, 194, 5, 19.5, 36
        head = text('See the train before you book the flight', L, 64, 25.5, True)
    tx, trail = R - 43 * tp, 20 * pp
    css = (f'.a{{animation:a {t}s infinite both linear}}@keyframes a{{0%{{transform:translateX(-60px)}}34%,100%{{transform:translateX({num(W + trail)}px)}}}}'
           f'.t{{animation:t {t}s infinite both}}@keyframes t{{0%,28%{{transform:translateX({num(-tx - 44 * tp)}px);animation-timing-function:cubic-bezier(.1,.7,.2,1)}}56%,93%{{transform:none;animation-timing-function:cubic-bezier(.7,0,.9,.4)}}100%{{transform:translateX({num(46 * tp + 40)}px)}}}}')
    strip('ride', H, 'RideInstead: a plane flies past, then a train pulls in. See the train before you book the flight.', css,
          head + f'<clipPath id="k"><rect x="{u + 2}" width="{W - 2 * u - 4}" height="{H}"/></clipPath><g clip-path="url(#k)"><g class="a gone">' + bitmap(plane, 0, py, pp, RED)
          + f'<path d="M-12 {num(py + 4.5 * pp)}H{num(-trail)}" stroke="{RED}" stroke-width="{num(pp * .87)}" stroke-linecap="round" stroke-dasharray="0 {num(pp * 2.4)}"/></g><g class="t">'
          + bitmap(train, tx, rail - 8 * tp, tp, INK) + f'</g></g><path d="M{L} {rail}H{R}" stroke="{INK}" stroke-width="3"/><path d="M{L + 4} {rail + 6}H{R}" stroke="{INK}" stroke-width="7" stroke-dasharray="5 13" opacity=".55"/>'
          + text('here', L, rail + 30, lab) + text('there', R, rail + 30, lab, at='r'), phone)


def stats(data, phone):
    """The last six weeks, a column a day."""
    total, days, still_open, merged = data
    X, R, Y, H, b, s = (51, 339, 88, 256, 18, 14.5) if phone else (65, 781, 92, 288, 25.5, 19.5)
    P, top = (R - X) / len(days), max(1, max(n for _, n in days))
    unit = next(u for u in (1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 10 ** 9) if top <= u * 10)
    base = Y + 9.5 * (P if not phone else 10)
    gap = P if not phone else 10
    best = max(range(len(days)), key=lambda i: days[i][1])
    cols = ''
    for i, (_, n) in enumerate(days):
        x, full = X + (i + .5) * P, -(-n // unit)
        cols += f'<path d="M{num(x)} {num(base)}h0" stroke="{FAINT}"/>' if not full else (
            f'<path class="u" d="{"".join(f"M{num(x)} {num(base - k * gap)}h0" for k in range(full))}" stroke="{RED if i == best else INK}" style="animation-delay:{.2 + i * .02:.2f}s"/>')
    day, most = days[best]
    pulls = ', '.join(f'{n} {w}' for n, w in ((merged, 'merged'), (still_open, 'open')) if n) or 'none yet'
    when = f'{day.day} {day.strftime("%B")}'
    note = f'one dot is {unit}' if unit > 1 else 'one dot each'
    if phone:
        body = (text(f'{total:,} contributions', X, 42, b, True) + text('in the last year', X, 64, s) + text('Busiest', X, base + 26, s, fill=RED) + text(f'{when}, {most}', R, base + 26, s, fill=RED, at='r')
                + text('Pull requests', X, base + 46, s) + text(pulls, R, base + 46, s, at='r') + text(f'Six weeks, {note}', X, base + 66, s))
        H = round(base + 86)
    else:
        body = (text(f'{total:,} contributions', X, 60, b, True) + text('in the last year', R, 59, s, at='r')
                + text(f'Busiest: {when}, {most}', X, base + 40, s, fill=RED) + text(f'Pull requests: {pulls}', R, base + 40, s, at='r') + text(f'Last six weeks, {note}', X, base + 68, s))
        H = round(base + 92)
    strip('stats', H, f'{total:,} contributions in the last year. Pull requests: {pulls}. Busiest day: {when}, with {most}.',
          '.u{animation:u .2s both step-end}@keyframes u{0%{opacity:0}100%{opacity:1}}', body + f'<g stroke-width="{num(min(P, gap) * .82)}" stroke-linecap="round">{cols}</g>', phone)


def camera(phone):
    t = 9
    X1, X2, Y, P, cols, cx, k, H = (145, 249, 74, 15, 6, 51, .78, 192) if phone else (208, 529, 86, 21, 12, 65, 1, 216)

    def grid(x, on):
        columns = [''.join(f'M{num(x + (c + .5) * P)} {num(Y + (r + .5) * P)}h0' for r in range(5)) for c in range(cols)]
        ink = ''.join(f'<path class="m" d="{d}" stroke="{INK}" style="animation-delay:{c * 1.44 / cols - t:.2f}s"/>' for c, d in enumerate(columns)) if on else ''
        return f'<g stroke-width="{num(P * .81)}" stroke-linecap="round"><path d="{"".join(columns)}" stroke="{FAINT}"/>{ink}</g>'
    card = (f'<g transform="translate({cx} {Y - 6}) scale({k})"><g class="c"><path fill="#44362b" d="M6 0h62l26 26v84a6 6 0 0 1-6 6H6a6 6 0 0 1-6-6V6a6 6 0 0 1 6-6z"/><path d="M16 10v22M30 10v22M44 10v22M58 10v22" stroke="#e2d7ba" stroke-width="8"/>'
            + text('micro', 47, 72, 17, True, '#e2d7ba', 'c') + text('SD', 47, 94, 17, True, '#e2d7ba', 'c') + '</g></g>')
    b, s = (18, 14.5) if phone else (25.5, 19.5)
    label = (text('RAM', X1, 48, b, True) + text('Flash', X2, 48, b, True) + text('my code', X1, 170, s) + text('0 bytes', X2, 170, s)) if phone else (
        text('RAM', X1, 64, b, True) + text('my code', X1 + 252, 63, s, at='r') + text('Flash', X2, 64, b, True) + text('0 bytes', X2 + 252, 63, s, at='r'))
    css = (f'.c{{animation:c {t}s infinite both steps(8)}}@keyframes c{{0%{{transform:translateY(-220px)}}7%,68%{{transform:none}}75%,100%{{transform:translateY(-220px)}}}}'
           f'.m{{animation:m {t}s infinite both step-end}}@keyframes m{{0%{{opacity:0}}10%{{opacity:1}}74%{{opacity:0}}}}')
    strip('camera', H, 'Imou camera jailbreak: everything loads from the card into RAM. Flash gets 0 bytes, and without the card the camera is stock again.', css, card + label + grid(X1, True) + grid(X2, False), phone)


def tc100(phone):
    t = 8
    X, R, q, per, r, H, b, s, cy, dy = (51, 339, 49.6, 6, 18, 192, 18, 14.5, 92, 52) if phone else (65, 781, 61, 12, 21, 180, 25.5, 19.5, 116, 0)
    ball = ''
    for i in range(12):
        x, y, late = X + r + 2 + i % per * q, cy + i // per * dy, f'style="animation-delay:{.6 + i * .22:.2f}s"'
        ball += (f'<circle cx="{num(x)}" cy="{y}" r="{r}" stroke="{RED if i in (1, 2, 3) else INK}" stroke-width="2.4" stroke-dasharray="4 5"/><circle class="f" cx="{num(x)}" cy="{y}" r="{r + 1.5}" fill="{INK}" {late}/>'
                 + text(str(i + 1), x, y + s * .36, s, True, PAPER, 'c', f'class="f" {late}'))
    count = ''.join(text(f'{12 - i} left' if i < 12 else 'all closed', R, 63 + i * 60 - (17 if phone else 0), s, at='r') for i in range(13))
    css = (f'.f{{animation:f {t}s infinite both step-end}}@keyframes f{{0%{{opacity:0}}1%{{opacity:1}}90%{{opacity:0}}}}.k{{transform:translateY(-720px);animation:k {t}s infinite step-end}}@keyframes k{{0%{{transform:none}}'
           + ''.join(f'{(.68 + i * .22) / t * 100:.2f}%{{transform:translateY({-60 * (i + 1)}px)}}' for i in range(12)) + '98%{transform:none}}')
    top = 28 if phone else 40
    head = text('12 holes', X, 47 if phone else 64, b, True) + (text('red: critical', X, 180, 13, fill=RED) if phone else text('red: critical', X + long('12 holes', b) + 24, 63, s, fill=RED))
    strip('tc100', H, 'Twelve holes in the TC100 camera hack, closed one by one. Three of them were critical.', css,
          head + f'<clipPath id="c"><rect x="{X}" y="{top}" width="{R - X}" height="34"/></clipPath><g clip-path="url(#c)"><g class="k">{count}</g></g>' + ball, phone)


def end(phone):
    w, h, u = (390, 168, 24) if phone else (846, 196, 36)
    n = 22 if phone else 47
    teeth = ''.join(f'L{num(w - (i + .5) * w / n)} {h - (14 if i % 2 == 0 else 3)}' for i in range(n))
    body = (dots('THANK YOU', 195, 34, 3.6, at='c') + text('No refunds, it was all free', 195, 84, 14.5, at='c') + bars('github.com/alecspw', 65, 104, 260, 32)) if phone else (
        dots('THANK YOU', 423, 36, 5, at='c') + text('No refunds, it was all free', 423, 104, 19.5, at='c') + bars('github.com/alecspw', 243, 126, 360, 40))
    save(('phone-' if phone else '') + 'end', (0, 0, w, h), 'Thank you. No refunds, it was all free.', '',
         f'<clipPath id="z"><path d="M0 0H{w}V{h - 6}{teeth}L0 {h - 6}z"/></clipPath><g clip-path="url(#z)">{sheet(w, h, u)}{body}</g>')


if __name__ == '__main__':
    OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'art')
    os.makedirs(OUT, exist_ok=True)
    today = datetime.datetime.now(datetime.timezone.utc).date()  # a new bill at 00:00 UTC, like ringd
    number, project = f'{(today - FIRST_BILL).days + 1:04d}', last_project()
    numbers = activity()
    for small in (False, True):
        receipt(number, today, project, small)
        for part in (ringd, ride, camera, tc100, end):
            part(small)
        if numbers:
            stats(numbers, small)
    print(f'printed bill #{number}, last worked on {project}')
