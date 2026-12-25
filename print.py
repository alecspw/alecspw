"""Prints the receipt: every picture on this profile comes from here. Standard library only.

    python print.py            today's receipt, last project read from the GitHub API
    python print.py --offline  the same without the network
"""
import datetime, json, os, re, sys, urllib.request

FIRST_BILL = datetime.date(2026, 12, 25)
INK, RED, PAPER, EDGE, FAINT, BOARD = '#2f2685', '#c0392b', '#f1ede1', '#e7e2d3', '#d3cdba', '#2b2622'
ITEMS = [('RINGD', '56 B/PLAYER'), ('RIDEINSTEAD', '668 KB'), ('IMOU JAILBREAK', '0 B TO FLASH'),
         ('TC100 FIXES', '12 PATCHES'), ('MODERNGYM', 'NO TELEMETRY'), ('MORSEL', 'ALL FREE')]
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
    """The public repo pushed to most recently. Whatever comes back is cut down to characters the printer has."""
    if '--offline' in sys.argv:
        return 'IMOU-SD-JAILBREAK'
    r = urllib.request.Request('https://api.github.com/users/alecspw/repos?sort=pushed&per_page=20', headers={'User-Agent': 'receipt'})
    if os.environ.get('GITHUB_TOKEN'):
        r.add_header('Authorization', 'Bearer ' + os.environ['GITHUB_TOKEN'])
    with urllib.request.urlopen(r, timeout=20) as f:
        repos = json.loads(f.read(4 << 20))
    names = [p['name'] for p in repos if not p['private'] and p['name'] not in ('alecspw', 'alecspw.github.io') and not p['name'].endswith('-timetable')]
    name = re.sub(r'[^A-Z0-9-]', '', names[0].upper())[:23].strip('-')
    if not name:
        raise SystemExit('no usable project name')
    return name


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


def dash(a, b, y, w=3):
    return f'<path d="M{a} {y}H{b}" stroke="{INK}" stroke-width="{w}" stroke-dasharray="{num(w * 2.3)} {num(w * 2.3)}" opacity=".65"/>'


def leader(a, b, y, w):
    return f'<path d="M{num(a)} {num(y)}H{num(b)}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="0 {num(w * 3.4)}"/>' if b - a > 8 else ''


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


def save(name, box, title, css, body, board=True):
    x, y, w, h = box
    bg = (f'<defs><pattern id="g" width="44" height="44" patternUnits="userSpaceOnUse"><circle cx="22" cy="22" r="5.5" fill="#191512"/></pattern></defs>'
          f'<rect x="-9" y="{y - 9}" width="{w + 18}" height="{h + 18}" fill="{BOARD}"/><rect x="-9" y="{y - 9}" width="{w + 18}" height="{h + 18}" fill="url(#g)"/>') if board else ''
    css += '@media (prefers-reduced-motion:reduce){*{animation:none!important}.gone{opacity:0}}'
    with open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf8', newline='\n') as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{w}" height="{h}" fill="none" role="img" aria-label="{title}"><title>{title}</title><style>{css}</style>{bg}{body}</svg>\n')


def sheet(w, h, u, y0=0):
    """Tractor paper: u is the width of the strip with the holes."""
    p = u if u > 30 else 24
    hole = ''.join(f'M{num(x)} {num(y)}h0' for x in (u / 2, w - u / 2) for y in [y0 + p / 2 + i * p for i in range(int((h - y0) / p) + 1)])
    return (f'<rect y="{y0}" width="{w}" height="{h - y0}" fill="{EDGE}"/><rect x="{u}" y="{y0}" width="{w - 2 * u}" height="{h - y0}" fill="{PAPER}"/>'
            f'<path d="{hole}" stroke="#16120f" stroke-width="{num(p * .375)}" stroke-linecap="round"/>'
            f'<path d="M{u} {y0}V{h}M{w - u} {y0}V{h}" stroke="#3c3228" stroke-opacity=".35" stroke-width="{num(p / 28)}" stroke-dasharray="{num(p / 7)} {num(p / 7)}"/>')


# ---------------------------------------------------------------- the printer

GRAD = ('<defs><linearGradient id="sh" x2="0" y2="1"><stop stop-opacity="0"/><stop offset="1" stop-opacity=".42"/></linearGradient>'
        '<linearGradient id="to" x2="0" y2="1"><stop stop-color="#d8cca9"/><stop offset="1" stop-color="#e5dbbf"/></linearGradient>'
        '<linearGradient id="fr" x2="0" y2="1"><stop stop-color="#c9bb97"/><stop offset="1" stop-color="#b3a37e"/></linearGradient></defs>')
REAR = '<path d="M30 20h330l8 28H22z" fill="#8f805f"/><path d="M22 48h346v14H22z" fill="#2a2119"/>'


def machine(bill):
    well = 'rx="6" fill="#5a4636" stroke="#2f241b" stroke-width="2"/>'
    return ('<g class="j"><rect x="24" y="36" width="342" height="24" fill="url(#sh)"/><path d="M0 96L10 60H380L390 96z" fill="url(#to)"/><path d="M10 60H380" stroke="#2a2119" stroke-width="2"/>'
            '<path d="M0 96H390V168H0z" fill="url(#fr)"/><path d="M0 96H390" stroke="#f3ead0" stroke-width="2"/><path d="M0 96L10 60M390 96L380 60" stroke="#8f805f" stroke-width="2"/>'
            f'<rect x="12" y="104" width="80" height="44" {well}<rect x="298" y="104" width="80" height="44" {well}<rect x="100" y="104" width="190" height="56" {well}'
            '<rect x="16" y="108" width="72" height="36" rx="4" fill="#2a2b23"/>' + dots('PRINTING', 52, 121, 1.35, '#c9cdb4', at='c', attr='class="on"') + dots('READY', 52, 121, 1.35, '#c9cdb4', at='c', attr='class="off"')
            + '<rect x="302" y="114" width="72" height="30" rx="6" fill="#44362b"/><rect x="302" y="112" width="72" height="30" rx="6" fill="#b2a27c"/><rect x="302" y="108" width="72" height="30" rx="6" fill="#e2d7ba"/>'
            + dots('FEED', 338, 117, 1.7, '#44362b', at='c') + '<circle class="led" cx="116" cy="120" r="4" fill="#8b7ee8" stroke="#2f241b" stroke-width="1.5"/>'
            + dots('ONLINE', 128, 115, 1.4, '#cdbf9b') + dots('BILL NO.', 113, 140, 1.4, '#cdbf9b') + '<rect x="190" y="135" width="52" height="19" rx="3" fill="#2a2b23" stroke="#2f241b" stroke-width="1.5"/>'
            + dots(bill, 216, 140, 1.4, '#c9cdb4', at='c') + '<rect y="168" width="390" height="8" fill="#5a3e2a"/><path d="M0 172h390M0 175h390" stroke="#44301f"/></g>')


def receipt(bill, date, last, phone):
    """One tall scene, cut into slices so each line can be a link. A slice holds all the paper that passes behind it."""
    items = []  # (top, drawing)
    add = lambda y, d: items.append((y, d))
    if phone:
        W, s, mx, slot, L, R = 390, 1, 0, 716, 58, 332
        row0, step, cut0, u = 212, 48, 204, 24
        add(40, dots('ALECS', L, 40, 9.45, k=.86))
        add(122, dots('SMALL, FAST SOFTWARE', 195, 122, 2.2, at='c')), add(144, dots('THAT TRUSTS NO INPUT', 195, 144, 2.2, at='c'))
        add(172, dots('BILL #' + bill, L, 172, 1.9) + dots(date, R, 172, 1.9, at='r')), add(196, dash(L, R, 196, 2))
        for i, (a, z) in enumerate(ITEMS):
            y = row0 + i * step
            add(y, dots(f'{i + 1} {a}', L, y, 2.3) + leader(L + 28, R - wide(z, 1.9) - 7, y + 34, 2) + dots(z, R, y + 22, 1.9, at='r'))
        add(498, dash(L, R, 498, 2)), add(512, dots('TOTAL', L, 512, 3) + dots('$0.00', R, 512, 3, at='r'))
        add(547, dots('LAST WORKED ON', L, 547, 1.9)), add(565, dots(last, R, 565, 1.9, at='r'))
        add(590, f'<rect x="{195 - 131}" y="590" width="262" height="33" fill="{INK}"/>' + dots('EVERY INPUT CHECKED', 195, 599, 2.1, PAPER, at='c'))
        add(636, bars('alecspw', 95, 636, 200, 36)), add(680, dots('ALECSPW', 195, 680, 1.8, at='c'))
    else:
        W, s, mx, slot, L, R = 846, 1.85, 62, 955, 168, 678
        row0, step, cut0, u = 351, 44, 340, 44
        add(68, dots('ALECS', L, 68, 17.58, k=.86))
        add(222, dots('SMALL, FAST SOFTWARE', 423, 222, 3, at='c')), add(253, dots('THAT TRUSTS NO INPUT', 423, 253, 3, at='c'))
        add(291, dots('BILL #' + bill, L, 291, 2.85) + dots(date, R, 291, 2.85, at='r')), add(326, dash(L, R, 326))
        for i, (a, z) in enumerate(ITEMS):
            y = row0 + i * step
            add(y, dots(f'{i + 1} {a}', L, y, 2.85) + leader(L + wide(f'{i + 1} {a}', 2.85) + 12, R - wide(z, 2.85) - 9, y + 18, 2.6) + dots(z, R, y, 2.85, at='r'))
        add(617, dash(L, R, 617)), add(641, dots('TOTAL', L, 641, 4.4) + dots('$0.00', R, 641, 4.4, at='r'))
        add(694, dots('LAST WORKED ON', L, 694, 2.85)), add(722, dots(last, R, 722, 2.85, at='r'))
        add(762, f'<rect x="233" y="762" width="380" height="46" fill="{INK}"/>' + dots('EVERY INPUT CHECKED', 423, 774.5, 3, PAPER, at='c'))
        add(832, bars('alecspw', 273, 832, 300, 54)), add(896, dots('ALECSPW', 423, 896, 2.4, at='c'))
    my = slot - 60 * s
    H, end, t, n = round(my + 176 * s), round(slot + 4), 7.2, 36
    feed = f'.p{{animation:p {t}s .6s both steps({n})}}@keyframes p{{0%{{transform:translateY({end}px)}}100%{{transform:none}}}}'
    mach = (f'.j{{animation:j .1s .6s {int(t * 10)} steps(2)}}@keyframes j{{50%{{transform:translate(.4px,.3px)}}}}.led{{animation:l .4s .6s {int(t / .4)} steps(2)}}@keyframes l{{50%{{opacity:.25}}}}'
            f'.on{{opacity:0;animation:a {t + .6}s both step-end}}@keyframes a{{0%{{opacity:1}}100%{{opacity:0}}}}.off{{animation:o {t + .6}s both step-end}}@keyframes o{{0%{{opacity:0}}100%{{opacity:1}}}}')
    cuts = [0] + [cut0 + step * i for i in range(len(ITEMS) + 1)] + [H]
    pre = 'phone-' if phone else ''
    names = ['top', *(a.split()[0].lower() for a, _ in ITEMS), 'printer']
    titles = ['ALECS. Small, fast software that trusts no input.', *(f'{i}. {a}: {z}' for i, (a, z) in enumerate(ITEMS, 1)), f'Total $0.00. Last worked on {last}. Every input checked.']
    for k, name in enumerate(names):
        a, b = cuts[k], cuts[k + 1]
        lastone = k == len(names) - 1
        ink = ''.join(d for y, d in items if y < b)
        paper = f'<g class="p"><g transform="translate({num(mx + 24 * s)})">{sheet(round(342 * s), end + 60, u)}</g>{ink}</g>'
        if lastone:
            place = f'<g transform="translate({mx} {num(my)}) scale({s})">'
            paper = f'<clipPath id="s"><rect width="{W}" height="{slot}"/></clipPath>{GRAD}{place}{REAR}</g><g clip-path="url(#s)">{paper}</g>{place}{machine(bill)}</g>'
        save(pre + 'receipt-' + name, (0, a, W, b - a), titles[k], feed + (mach if lastone else ''), paper)


# ---------------------------------------------------------------- the strips

def strip(name, h, title, css, body, phone):
    w = 390 if phone else 846
    save(('phone-' if phone else '') + name, (0, 0, w, h), title, css, sheet(w, h, 24 if phone else 44) + body, board=False)


def ringd(phone):
    t = 11
    X, Y, P, cols, gap = (51, 92, 9, 32, 10) if phone else (65, 106, 11.2, 64, 13)
    at = lambda i: f'M{num(X + (i % cols + .5) * P)} {Y + i // cols * gap}h0'
    rows, group = 256 // cols, {}
    for i in range(56, 256):
        group.setdefault((i % cols // 4, i // cols), []).append(at(i))
    gone = ''.join(f'<path class="h gone" d="{"".join(d)}" stroke="{RED}" style="animation-delay:{(rows - 1 - r) * 1.28 / rows + q * .02 - t:.2f}s"/>' for (q, r), d in group.items())
    if phone:
        before = dots('1 PLAYER', X, 28, 2.4) + dots('256 BYTES, 4 CACHE LINES', X, 54, 2)
        after = dots('1 PLAYER', X, 28, 2.4) + dots('56 BYTES, 1 CACHE LINE', X, 54, 2) + dots('56 USED', X, 124, 2) + dots('8 FREE', 339, 124, 2, '#7d7668', at='r')
    else:
        labels, c = '', 0
        for n, k in [('ID', 8), ('NAME', 16), ('SCORE', 8), ('DAYS', 8), ('STREAK', 8), ('HISTORY', 8)]:
            x = X + c * P
            labels += f'<path d="M{num(x + 1)} {Y + 14}v7h{num(k * P - 4)}v-7" stroke="{INK}" stroke-width="2"/>' + dots(n, x + 1, Y + 30, 1.95)
            c += k
        labels += dots('FREE', X + 56 * P + 8, Y + 30, 1.95, '#7d7668')
        before, after = dots('1 PLAYER: 256 BYTES, 4 CACHE LINES', X, 42, 3.35), dots('1 PLAYER: 56 BYTES, 1 CACHE LINE', X, 42, 3.35) + labels
    css = (f'.h{{animation:h {t}s infinite both step-end}}@keyframes h{{0%{{opacity:1}}17%{{opacity:0}}97%{{opacity:1}}}}.w{{opacity:0;animation:w {t}s infinite step-end}}@keyframes w{{0%{{opacity:1}}29%{{opacity:0}}97%{{opacity:1}}}}'
           f'.n{{animation:n {t}s infinite step-end}}@keyframes n{{0%{{opacity:0}}31%{{opacity:1}}97%{{opacity:0}}}}')
    strip('ringd', 182 if phone else 200, 'One ringd player used to take 256 bytes. Now it takes 56 and fits in one 64-byte cache line.', css,
          f'<g class="w">{before}</g><g class="n">{after}</g><g stroke-width="{7.4 if phone else 9}" stroke-linecap="round"><path d="{"".join(map(at, range(64)))}" stroke="{FAINT}"/><path d="{"".join(map(at, range(56)))}" stroke="{INK}"/>{gone}</g>', phone)


def ride(phone):
    t = 11
    plane = ['...#.......', '...##......', '#...##.....', '##..######.', '###########', '##..######.', '#...##.....', '...##......', '...#.......']
    w = '#############.'
    train = [w * 2 + '###########....', w * 2 + '#############..', '#..#..#..#..#.' * 2 + '#..#..#..#...#.', '#..#..#..#..#.' * 2 + '#..#..#..#....#',
             w * 2 + '###############', w * 2 + '###############', '.##.......##..' * 2 + '.##........##..']
    if phone:
        W, H, L, R, py, pp, rail, tp, lab, u = 390, 226, 51, 339, 78, 3.4, 178, 3.6, 2.1, 24
        head = dots('SEE THE TRAIN BEFORE', 195, 26, 2.3, at='c') + dots('YOU BOOK THE FLIGHT', 195, 49, 2.3, at='c')
    else:
        W, H, L, R, py, pp, rail, tp, lab, u = 846, 262, 65, 781, 82, 4.6, 201, 5, 2.4, 44
        head = dots('SEE THE TRAIN BEFORE YOU BOOK THE FLIGHT', 423, 36, 2.9, at='c')
    tx, trail = R - 43 * tp, 20 * pp
    css = (f'.a{{animation:a {t}s infinite both linear}}@keyframes a{{0%{{transform:translateX(-60px)}}34%,100%{{transform:translateX({num(W + trail)}px)}}}}'
           f'.t{{animation:t {t}s infinite both}}@keyframes t{{0%,28%{{transform:translateX({num(-tx - 44 * tp)}px);animation-timing-function:cubic-bezier(.1,.7,.2,1)}}56%,93%{{transform:none;animation-timing-function:cubic-bezier(.7,0,.9,.4)}}100%{{transform:translateX({num(46 * tp + 40)}px)}}}}')
    strip('ride', H, 'RideInstead: a plane flies past, then a train pulls in. See the train before you book the flight.', css,
          head + f'<clipPath id="k"><rect x="{u + 2}" width="{W - 2 * u - 4}" height="{H}"/></clipPath><g clip-path="url(#k)"><g class="a gone">' + bitmap(plane, 0, py, pp, RED)
          + f'<path d="M-12 {num(py + 4.5 * pp)}H{num(-trail)}" stroke="{RED}" stroke-width="{num(pp * .87)}" stroke-linecap="round" stroke-dasharray="0 {num(pp * 2.4)}"/></g><g class="t">'
          + bitmap(train, tx, rail - 8 * tp, tp, INK) + f'</g></g><path d="M{L} {rail}H{R}" stroke="{INK}" stroke-width="3"/><path d="M{L + 4} {rail + 6}H{R}" stroke="{INK}" stroke-width="7" stroke-dasharray="5 13" opacity=".55"/>'
          + dots('HERE', L, rail + 21, lab) + dots('THERE', R, rail + 21, lab, at='r'), phone)


def camera(phone):
    t = 12
    X1, X2, Y, P, cols, cx, k, H = (145, 249, 70, 15, 6, 51, .78, 190) if phone else (208, 510, 82, 21, 12, 60, 1, 232)

    def grid(x, on):
        columns = [''.join(f'M{num(x + (c + .5) * P)} {num(Y + (r + .5) * P)}h0' for r in range(5)) for c in range(cols)]
        ink = ''.join(f'<path class="m" d="{d}" stroke="{INK}" style="animation-delay:{c * 1.44 / cols - t:.2f}s"/>' for c, d in enumerate(columns)) if on else ''
        return f'<g stroke-width="{num(P * .81)}" stroke-linecap="round"><path d="{"".join(columns)}" stroke="{FAINT}"/>{ink}</g>'
    card = (f'<g transform="translate({cx} {Y - 8}) scale({k})"><g class="c"><path fill="#44362b" d="M6 0h62l26 26v84a6 6 0 0 1-6 6H6a6 6 0 0 1-6-6V6a6 6 0 0 1 6-6z"/><path d="M16 10v22M30 10v22M44 10v22M58 10v22" stroke="#e2d7ba" stroke-width="8"/>'
            + dots('MICRO', 47, 58, 2.2, '#e2d7ba', at='c') + dots('SD', 47, 80, 2.2, '#e2d7ba', at='c') + '</g></g>')
    text = (dots('RAM', X1, 40, 2.3) + dots('FLASH', X2, 40, 2.3) + dots('MY CODE', X1, 156, 2) + dots('0 BYTES', X2, 156, 2)) if phone else (dots('RAM: MY CODE', X1, 42, 3) + dots('FLASH: 0 BYTES', X2, 42, 3))
    css = (f'.c{{animation:c {t}s infinite both steps(8)}}@keyframes c{{0%{{transform:translateY(-220px)}}7%,68%{{transform:none}}75%,100%{{transform:translateY(-220px)}}}}'
           f'.m{{animation:m {t}s infinite both step-end}}@keyframes m{{0%{{opacity:0}}10%{{opacity:1}}74%{{opacity:0}}}}')
    strip('camera', H, 'Imou camera jailbreak: everything loads from the card into RAM. Flash gets 0 bytes, and without the card the camera is stock again.', css, card + text + grid(X1, True) + grid(X2, False), phone)


def tc100(phone):
    t = 12
    X, q, per, r, H, p, cy, dy = (51, 48.5, 6, 18, 206, 2.4, 96, 54) if phone else (65, 59.5, 12, 21, 176, 3.35, 116, 0)
    b = ''
    for i in range(12):
        x, y, late = X + r + 4 + i % per * q, cy + i // per * dy, f'style="animation-delay:{.9 + i * .45:.2f}s"'
        b += (f'<circle cx="{num(x)}" cy="{y}" r="{r}" stroke="{RED if i in (1, 2, 3) else INK}" stroke-width="3" stroke-dasharray="4 5"/><circle class="f" cx="{num(x)}" cy="{y}" r="{r + 2}" fill="{INK}" {late}/>'
              + dots(f'{i + 1:02d}', x, y - 8 * r / 21, 2.3 * r / 21, PAPER, at='c', attr=f'class="f" {late}'))
    count = ''.join(dots(f'{12 - i:2d}', X + wide('HOLES LEFT: ', p) + p, 32 + i * 40, p) for i in range(13))
    css = (f'.f{{animation:f {t}s infinite both step-end}}@keyframes f{{0%{{opacity:0}}1%{{opacity:1}}90%{{opacity:0}}}}.k{{transform:translateY(-480px);animation:k {t}s infinite step-end}}@keyframes k{{0%{{transform:none}}'
           + ''.join(f'{(1.02 + i * .45) / t * 100:.2f}%{{transform:translateY({-40 * (i + 1)}px)}}' for i in range(12)) + '98%{transform:none}}')
    key = dots('RED: CRITICAL', X, 180, 1.9, RED) if phone else dots('RED: CRITICAL', 781, 36, 2.2, RED, at='r')
    strip('tc100', H, 'Twelve holes in the TC100 camera hack, closed one by one. Three of them were critical.', css,
          dots('HOLES LEFT:', X, 32, p) + f'<clipPath id="c"><rect x="{X}" y="28" width="700" height="32"/></clipPath><g clip-path="url(#c)"><g class="k">{count}</g></g>' + key + b, phone)


def end(phone):
    w, h, u = (390, 170, 24) if phone else (846, 196, 44)
    teeth = ''.join(f'L{num(w - (i + .5) * w / (22 if phone else 47))} {h - (16 if i % 2 == 0 else 3)}' for i in range(22 if phone else 47))
    text = (dash(51, 339, 18, 2) + dots('THANK YOU,', 195, 36, 3, at='c') + dots('COME AGAIN', 195, 64, 3, at='c') + dots('NO REFUNDS. ALL FREE.', 195, 98, 2.1, at='c') + bars('github.com/alecspw', 65, 124, 260, 24)) if phone else (
        dash(65, 781, 20) + dots('THANK YOU, COME AGAIN', 423, 46, 4.4, at='c') + dots('NO REFUNDS. IT WAS ALL FREE.', 423, 98, 2.9, at='c') + bars('github.com/alecspw', 243, 132, 360, 36))
    save(('phone-' if phone else '') + 'end', (0, 0, w, h), 'Thank you, come again. No refunds, it was all free.', '',
         f'<clipPath id="z"><path d="M0 0H{w}V{h - 8}{teeth}L0 {h - 8}z"/></clipPath><g clip-path="url(#z)">{sheet(w, h, u)}{text}</g>', board=False)


if __name__ == '__main__':
    OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'art')
    os.makedirs(OUT, exist_ok=True)
    today = datetime.datetime.now(datetime.timezone.utc).date()  # a new bill at 00:00 UTC, like ringd
    number, project = f'{(today - FIRST_BILL).days + 1:04d}', last_project()
    for small in (False, True):
        receipt(number, today.strftime('%d/%m/%Y'), project, small)
        for part in (ringd, ride, camera, tc100, end):
            part(small)
    print(f'printed bill #{number}, last worked on {project}')
