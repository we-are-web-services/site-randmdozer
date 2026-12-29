"""One-time builder: turns the saved copy of the old site into block markup in content/pages/.
The page files are the source from here on; rerunning overwrites hand edits."""
import json, re, html, pathlib

HERE = pathlib.Path(__file__).parent
ORIG = HERE / 'original'
U = '/wp-content/uploads/'
S = U + '2025/09/'
PHONE = 'tel:361-212-7252'

def c(name, attrs=None):
    return f'<!-- wp:{name} ' + (json.dumps(attrs, separators=(',', ':')).replace('--', '\\u002d\\u002d') + ' ' if attrs else '')

def block(name, inner, attrs=None):
    return c(name, attrs) + '-->\n' + inner + f'\n<!-- /wp:{name} -->\n'

def cls(*x):
    return ' '.join(i for i in x if i)

def H(level, text, center=False):
    a = {}
    if level != 2: a['level'] = level
    if center: a['textAlign'] = 'center'
    k = cls('wp-block-heading', center and 'has-text-align-center')
    return block('heading', f'<h{level} class="{k}">{text}</h{level}>', a or None)

def P(text, center=False, klass=None):
    a = {}
    if center: a['align'] = 'center'
    if klass: a['className'] = klass
    k = cls(center and 'has-text-align-center', klass)
    return block('paragraph', f'<p class="{k}">{text}</p>' if k else f'<p>{text}</p>', a or None)

def UL(items, klass='rmd-arrows'):
    li = ''.join(block('list-item', f'<li>{i}</li>') for i in items)
    return block('list', f'<ul class="{cls("wp-block-list", klass)}">{li}</ul>', {'className': klass} if klass else None)

def BTN(text, href, center=False):
    one = block('button', f'<div class="wp-block-button"><a class="wp-block-button__link wp-element-button" href="{href}">{text}</a></div>')
    a = {'layout': {'type': 'flex', 'justifyContent': 'center'}} if center else None
    return block('buttons', f'<div class="wp-block-buttons">{one}</div>', a)

def IMG(path, alt, link=None, klass=None):
    tag = f'<img src="{path}" alt="{html.escape(alt)}"/>'
    if link: tag = f'<a href="{link}">{tag}</a>'
    a = {**({'linkDestination': 'custom'} if link else {}), **({'className': klass} if klass else {})}
    return block('image', f'<figure class="{cls("wp-block-image", klass)}">{tag}</figure>', a or None)

def VIDEO(path, poster=None, loop=False):
    p = f' poster="{poster}"' if poster else ''
    return block('video', f'<figure class="wp-block-video"><video controls{" loop" if loop else ""}{p} src="{path}"></video></figure>')

def HERO(img, title, sub=None, button=('Contact Us', '/contact/'), dim=60, extra='', kicker=None):
    left = 'rmd-hero-left' in extra
    inner = (P(kicker, klass='rmd-kicker') if kicker else '') + H(1, title, not left) + (P(sub, not left) if sub else '') + BTN(*button, center=not left)
    a = {'url': img, 'dimRatio': dim, 'overlayColor': 'ink', 'isUserOverlayColor': True, 'align': 'full', 'className': cls('rmd-hero', extra)}
    body = (f'<div class="{cls("wp-block-cover", "alignfull", "rmd-hero", extra)}"><span aria-hidden="true" class="wp-block-cover__background has-ink-background-color{"" if dim == 50 else f" has-background-dim-{dim}"} has-background-dim"></span>'
            f'<img class="wp-block-cover__image-background" alt="" src="{img}" data-object-fit="cover"/><div class="wp-block-cover__inner-container">{inner}</div></div>')
    return block('cover', body, a)

def GROUP(inner, klass, layout=None, full=False):
    a = {'className': klass, 'layout': layout or {'type': 'constrained'}}
    if full: a = {'align': 'full', **a}
    return block('group', f'<div class="{cls("wp-block-group", full and "alignfull", klass)}">{inner}</div>', a)

def SECTION(inner, alt=False, klass=None):
    return GROUP(inner, cls('rmd-section', alt and 'rmd-alt', klass), full=True)

def GRID(items, klass=None):
    k = cls('rmd-cards', len(items) == 4 and 'rmd-four', klass)
    return GROUP(''.join(items), k, {'type': 'default'})

def CARD(title, body='', icon=None):
    k = cls('rmd-card', icon and (('rmd-num' if icon.startswith('number') else 'rmd-ic') + ' i-' + icon))
    return GROUP(H(3, title, True) + body, k, {'type': 'default'})

def COLS(*cols, klass=None, full=False):
    inner = ''.join(block('column', f'<div class="{cls("wp-block-column", k)}">{x}</div>', {'className': k} if k else None) for x, k in cols)
    a = {'align': 'full' if full else 'wide', **({'className': klass} if klass else {})}
    return block('columns', f'<div class="{cls("wp-block-columns", "alignfull" if full else "alignwide", klass)}">{inner}</div>', a)

def MEDIA_TEXT(text, media, media_first=False, klass='', phone_media_first=True):
    a, b = (media, None), (text, None)
    k = cls('rmd-cols', klass, phone_media_first and 'rmd-m-media')
    return COLS(a, b, klass=k) if media_first else COLS(b, a, klass=k)

def SPLIT(text, img, alt, klass=None):
    return COLS((text, 'rmd-dark'), (IMG(img, alt), None), klass=cls('rmd-split', klass), full=True)

# --- reviews, copied word for word from the old Home page ---
AVATARS = ['#8e24aa', '#6d4c41', '#607d8b', '#5c6bc0', '#00897b', '#c2185b', '#f4511e', '#3949ab', '#7cb342']
def reviews():
    h = (ORIG / 'html/home.html').read_text()
    names = [re.sub(r'<[^>]+>', '', html.unescape(n)).strip() for n in re.findall(r'class="ti-name"[^>]*>\s*(.*?)\s*</div>', h, re.S)]
    texts = [html.unescape(re.sub(r'<[^>]+>', '', t)).strip() for t in re.findall(r'class="ti-review-text-container[^"]*"[^>]*>\s*(.*?)\s*</div>', h, re.S)]
    assert names and len(names) == len(texts), (len(names), len(texts))
    cards = [GROUP(P(f'<span class="rmd-av" style="background:{AVATARS[i % len(AVATARS)]}">{html.escape(n[0])}</span><strong>{html.escape(n)}</strong><em>1 year ago</em>', klass='rmd-who')
                   + P('★★★★★', klass='rmd-stars') + P(html.escape(t, quote=False), klass='rmd-quote'), 'rmd-review', {'type': 'default'})
             for i, (n, t) in enumerate(zip(names, texts))]
    row = GROUP(''.join(cards), 'rmd-reviews', {'type': 'default'})
    return SECTION(H(2, f'What {Y("Our Customers")} Are Saying', True) + row, True, 'rmd-reviews-wrap'), len(cards)

def Y(t):
    return f'<mark style="background-color:rgba(0, 0, 0, 0);color:#FFCC00" class="has-inline-color">{t}</mark>'

SERVICES = [('Brush Clearing', '/brush-clearing/', 'IMG_5756.jpg', 'Brush clearing project by R&M Dozer Service in Goliad, TX'),
            ('Pond & Lakes', '/pond-lakes/', 'IMG_9956.jpg', 'Pond construction by R&M Dozer Service in Goliad, TX'),
            ('Land Clearing', '/land-grading/', 'R-M-Dozer-Service-LLC-homeimage9-1920w.webp', 'Land grading with a dozer in Goliad, TX'),
            ('Fence Line Clearing', '/fence-line-clearing/', 'IMG_3329.jpg', 'Fence line clearing by R&M Dozer Service in Goliad, TX')]
SERVICE_CARDS = GRID([GROUP(IMG(S + f, alt) + H(3, f'<a href="{url}">{html.escape(n)}</a>'), 'rmd-service', {'type': 'default'}) for n, url, f, alt in SERVICES])

POSTER = U + '2026/11/bulldozer-services-see-us-in-action-gallery-goliad-tx-rm-dozer-service.webp'
pages = {}
REVIEWS, N_REVIEWS = reviews()

# ---------------- page text ----------------
exec((HERE / 'page-text.py').read_text())

out = HERE / 'pages'
out.mkdir(exist_ok=True)
for slug, markup in pages.items():
    (out / f'{slug}.html').write_text(markup)

meta = []
for p in json.loads((ORIG / 'pages.json').read_text()):
    h = (ORIG / f"html/{p['slug']}.html").read_text()
    d = re.search(r'name="description" content="([^"]*)"', h)
    meta.append({'slug': p['slug'], 'name': html.unescape(p['title']['rendered']),
                 'seo_title': html.unescape(re.search(r'<title>(.*?)</title>', h, re.S).group(1)),
                 'seo_description': html.unescape(d.group(1)) if d else ''})
assert sorted(m['slug'] for m in meta) == sorted(pages)
(HERE / 'pages.json').write_text(json.dumps(meta, indent=1) + '\n')
print('pages', len(pages), 'reviews', N_REVIEWS)
