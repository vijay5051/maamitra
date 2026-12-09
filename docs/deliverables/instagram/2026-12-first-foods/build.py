"""Generate the MaaMitra 'First foods' carousel as HTML (one div per slide)."""
import html, pathlib, sys

REPO = pathlib.Path('/home/user/maamitra')
FONTS = pathlib.Path('/tmp/claude-0/s/308099686743/scratchpad/npm/package')
ILL = REPO / 'assets/illustrations'
OUT = pathlib.Path(sys.argv[1])

E = html.escape
TOTAL = 10

# food colour per item (fill of the little bowl)
def bowl(color, dots='rgba(255,255,255,.55)', size=1.0):
    return (f'<div class="bowl" style="--food:{color};--dots:{dots};--s:{size}">'
            '<i class="food"></i><i class="cup"></i></div>')

def header():
    return ('<div class="hdr"><div class="brand"><img src="file://%s"/>MaaMitra</div>'
            '<div class="url">maamitra.co.in</div></div>' % (REPO / 'assets/logo.png'))

def dots(i):
    return '<div class="dots">' + ''.join(
        f'<i class="{"on" if k == i else ""}"></i>' for k in range(TOTAL)) + '</div>'

def slide(i, body, extra_cls=''):
    return (f'<section class="slide {extra_cls}" id="s{i+1}">'
            '<i class="blob b1"></i><i class="blob b2"></i><i class="blob b3"></i>'
            f'{header()}{body}{dots(i)}</section>')

def title(t, sub, kicker=None):
    k = f'<div class="kicker">{E(kicker)}</div>' if kicker else ''
    return f'<div class="ttl">{k}<h1>{t}</h1><div class="sub">{E(sub)}</div></div><div class="body">'

def tip(text, icon='✓'):
    return f'</div><div class="tip"><b>{icon}</b><span>{text}</span></div>'

def tiles(items, cols=3, cls=''):
    out = [f'<div class="grid c{cols} {cls}">']
    for name, note, color in items:
        n = f'<div class="note">{E(note)}</div>' if note else ''
        out.append(f'<div class="tile">{bowl(color)}<div class="nm">{E(name)}</div>{n}</div>')
    out.append('</div>')
    return ''.join(out)

NT = '<i class="nt-flag"></i>'
def ill(name, cls):
    return f'<img class="ill {cls}" src="file://{ILL / name}.webp"/>'

S = []

# 1 — cover
S.append(slide(0, f'''
<div class="cover">
  <div class="kicker big">Starting solids at 6 months?</div>
  <h1 class="hero">First foods,<br/>made simple</h1>
  <div class="sub big">8 cheat-sheets to keep handy at mealtime</div>
</div>
{ill('quick-diet', 'cover-bowl')}
{ill('health-cat-baby', 'cover-baby')}
<div class="swipe">Swipe →</div>'''))

# 2 — textures
rows = [
    ('6', 'months', 'Smooth &amp; thick', 'Silky, lump-free purées and well-mashed foods.',
     'mashed moong dal · banana · steamed apple', '#F6D77A'),
    ('7', 'months', 'Mashed, with soft lumps', 'Mash with a fork instead of blending.',
     'khichdi · ragi porridge · sweet potato', '#EDBE5C'),
    ('8', 'months', 'Soft, small pieces', 'Stop mashing — offer soft, well-cooked bits.',
     'dal-rice · soft veggies · idli pieces', '#E3A851'),
    ('9', 'months +', 'Finger foods &amp; family meals', 'Soft strips baby can hold and squash.',
     'chilla strips · paneer · roti soaked in dal', '#C98E4B'),
]
r = ''.join(f'''<div class="row"><div class="age"><b>{a}</b><span>{u}</span></div>
  {bowl(c, size=1.15)}<div class="rtxt"><div class="nm">{h}</div><div class="desc">{E(d)}</div>
  <div class="eg"><b>Try:</b> {E(e)}</div></div></div>''' for a, u, h, d, e, c in rows)
S.append(slide(1, title('Texture, month by month', 'Move up a step once baby is managing well')
               + f'<div class="rows">{r}</div>'
               + tip('Every baby moves at their own pace — gagging is normal while learning.')))

# 3 — choking
choke = [
    ('Whole grapes', 'Quarter lengthwise', '#9C7BC4'),
    ('Cherry tomatoes', 'Cut into quarters', '#E8705A'),
    ('Whole nuts &amp; peanuts', 'Fine powder only', '#C8955B'),
    ('Blobs of nut butter', 'Spread thinly', '#D9A35E'),
    ('Whole makhana', 'Roast and powder', '#F1E6D2'),
    ('Raw apple / carrot', 'Steam soft or grate', '#F08A4B'),
    ('Whole chana &amp; peas', 'Mash or flatten', '#B7C97A'),
    ('Seeds &amp; stones', 'Remove, then chop small', '#7A3E58'),
    ('Dates &amp; raisins', 'Soak, then mash or chop', '#8A5A3C'),
    ('Popcorn', 'Not before age 4', '#F7E7A6'),
    ('Hard sweets &amp; toffee', 'Avoid completely', '#E7798E'),
    ('Paneer cubes', 'Thin strips or grated', '#FFF6E0'),
]
S.append(slide(2, title('Choking risks &amp; safer swaps', 'Size and shape matter more than the food itself')
               + tiles([(n.replace('&amp;', '&'), t, c) for n, t, c in choke], cols=4, cls='tight')
               + tip('Always seated upright and always watched — never while lying down or in a moving car.')))

# 4 — dals
start = [('Moong dal', 'split, yellow or green', '#F2D24B'), ('Masoor dal', 'red lentil', '#EE8A4E'),
         ('Toor / arhar', 'pigeon pea', '#EDC55A'), ('Urad dal', 'split, white', '#F3ECDD')]
nxt = [('Rajma', 'kidney beans', '#A63A3A'), ('Chole', 'chickpeas', '#D8AC6E'),
       ('Kala chana', 'black chickpeas', '#6B4430'), ('Lobia', 'black-eyed peas', '#EADBBE'),
       ('Besan', 'gram flour', '#F0D27A'), ('Sattu', 'roasted gram flour', '#D9BC8C')]
S.append(slide(3, title('Dals &amp; legumes', 'Soak, pressure-cook until very soft, then mash')
               + '<div class="band"><span>Start with — easiest to digest</span></div>'
               + tiles(start, cols=4)
               + '<div class="band"><span>Then add</span></div>'
               + tiles(nxt, cols=3)
               + tip('Mash whole beans well — their skins are hard for little ones to swallow.')))

# 5 — iron
plant = [('Ragi', '', '#9E6B5A'), ('Bajra', '', '#B9A27E'), ('Masoor dal', '', '#EE8A4E'),
         ('Rajma &amp; chana', '', '#A63A3A'), ('Palak &amp; methi', '', '#5E9B4F'),
         ('Ground til', '', '#E9DFC7')]
animal = [('Egg', 'fully cooked', '#F6C945'), ('Chicken', 'soft keema', '#E8C9A0'),
          ('Fish', 'deboned, flaked', '#F2A98A'), ('Mutton', 'soft keema', '#9C5A48')]
S.append(slide(4, title('Iron-rich foods', "Baby's iron stores start running low around 6 months", kicker='6 months +')
               + '<div class="split"><div><div class="band sm"><span>From plants 🌿</span></div>'
               + tiles([(n.replace('&amp;', '&'), t, c) for n, t, c in plant], cols=2, cls='tight')
               + '</div><div><div class="band sm"><span>From animals</span></div>'
               + tiles(animal, cols=2, cls='tight') + '</div></div>'
               + tip('Offer an iron-rich food at least twice a day.')))

# 6 — vitamin C
vitc = [('Amla', '', '#B9D36A'), ('Guava', '', '#F29A9A'), ('Mosambi &amp; orange', '', '#F5A63B'),
        ('Papaya', '', '#F28C4B'), ('Mango', '', '#F7C340'), ('Tomato', '', '#E5543F'),
        ('Capsicum', '', '#E4473A'), ('Kiwi', '', '#8DBB4C'), ('Lemon (a few drops)', '', '#F6E36A')]
pairs = [('Ragi porridge', 'mashed papaya'), ('Masoor khichdi', 'a squeeze of lemon'),
         ('Rajma-rice', 'soft tomato'), ('Palak dal', 'guava pieces')]
pp = ''.join(f'<div class="pair"><b>{E(a)}</b><i>+</i><span>{E(b)}</span></div>' for a, b in pairs)
S.append(slide(5, NT + title('Vitamin C helpers', 'They help baby absorb the iron from plant foods')
               + tiles([(n.replace('&amp;', '&'), t, c) for n, t, c in vitc], cols=3, cls='tight')
               + f'<div class="pairs"><div class="ptitle">Easy pairs to try</div>{pp}</div>' + '</div>'))

# 7 — fats
fats = [('Ghee', '', '#F6D366'), ('Cold-pressed groundnut oil', '', '#EBCB6A'),
        ('Til (sesame) oil', '', '#D8B65C'), ('Coconut oil', '', '#F7F3E8'),
        ('Ground walnuts &amp; almonds', '', '#B88A5A'), ('Avocado', '', '#9CC26A'),
        ('Full-fat dahi', '', '#FBF6EC'), ('Flaxseed powder', '', '#9A6B47'), ('Paneer', '', '#FFF2D6')]
S.append(slide(6, title('Good fats, from the first bite', 'Babies need fat for energy and brain growth')
               + tiles([(n.replace('&amp;', '&'), t, c) for n, t, c in fats], cols=3)
               + tip('A small spoon of ghee or oil stirred into meals is enough.')))

# 8 — allergens
allerg = [('Peanut', 'powder in porridge', '#D7A15E'), ('Egg', 'fully cooked, mashed', '#F6C945'),
          ('Dairy', 'plain dahi, soft paneer', '#FBF6EC'), ('Wheat', 'suji or daliya porridge', '#E9CF95'),
          ('Sesame (til)', 'ground into khichdi', '#E9DFC7'), ('Tree nuts', 'finely ground', '#B88A5A'),
          ('Soy', 'soft tofu', '#F4EBD3'), ('Fish', 'soft, deboned, mashed', '#F2A98A')]
S.append(slide(7, title('Common allergens', 'Start early, around 6 months — one at a time')
               + tiles(allerg, cols=4)
               + tip('Try one new allergen, wait 2–3 days, then keep giving it regularly. '
                     'If baby has severe eczema or a known allergy, ask your doctor first.', icon='!')))

# 9 — golden rules
rules = [('🧂', 'No added salt or sugar', 'Their kidneys and taste buds are still developing.'),
         ('🍯', 'No honey before age 1', 'Not even a lick — it can cause infant botulism.'),
         ('🥛', "No cow's milk as a drink", 'Small amounts in dahi or cooking are fine.'),
         ('🤱', 'Milk is still the main food', 'Breast milk or formula first; solids are practice.'),
         ('💧', 'Small sips of water', 'Offer a few sips in an open cup with meals.'),
         ('💜', 'Let baby lead', 'Stop when they turn away — no forcing, no distractions.')]
rr = ''.join(f'<div class="rule"><div class="ri">{a}</div><div><div class="nm">{E(b)}</div>'
             f'<div class="desc">{E(c)}</div></div></div>' for a, b, c in rules)
S.append(slide(8, NT + title('Golden rules till age 1', 'Keep these in mind at every meal')
               + f'<div class="rules">{rr}</div>' + '</div>'))

# 10 — CTA
S.append(slide(9, f'''
<div class="cover cta">
  <h1 class="hero">Save this for<br/>mealtime 💜</h1>
  <div class="sub big">Age-wise recipes and instant answers to<br/>“Can my baby eat this?” — in the MaaMitra app.</div>
  <div class="btn">maamitra.co.in · Get it on Google Play</div>
</div>
{ill('quick-recipes', 'cta-ill')}
<div class="disc">General guidance, not medical advice. Check with your paediatrician for your baby.</div>'''))

CSS = f'''
@font-face{{font-family:Lora;font-weight:700;src:url(file://{FONTS}/700Bold/Lora_700Bold.ttf)}}
@font-face{{font-family:Lora;font-weight:600;src:url(file://{FONTS}/600SemiBold/Lora_600SemiBold.ttf)}}
@font-face{{font-family:Lora;font-style:italic;font-weight:600;src:url(file://{FONTS}/600SemiBold_Italic/Lora_600SemiBold_Italic.ttf)}}
@font-face{{font-family:DM;font-weight:400;src:url(file://{REPO}/assets/fonts/DMSans_400Regular.ttf)}}
@font-face{{font-family:DM;font-weight:500;src:url(file://{REPO}/assets/fonts/DMSans_500Medium.ttf)}}
@font-face{{font-family:DM;font-weight:600;src:url(file://{REPO}/assets/fonts/DMSans_600SemiBold.ttf)}}
@font-face{{font-family:DM;font-weight:700;src:url(file://{REPO}/assets/fonts/DMSans_700Bold.ttf)}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#ddd;font-family:DM,sans-serif;color:#1C1033}}
.slide{{display:flex;flex-direction:column;position:relative;width:1080px;height:1350px;background:#FBF7F1;overflow:hidden;margin-bottom:20px;padding:150px 64px 0}}
.blob{{position:absolute;border-radius:50%}}
.b1{{width:520px;height:520px;right:-180px;top:-260px;background:#EEE6FA}}
.b2{{width:420px;height:420px;left:-220px;bottom:-200px;background:#FCE6E1}}
.b3{{width:200px;height:200px;right:-100px;bottom:260px;background:#E6EFE0}}
.hdr{{position:absolute;left:80px;right:72px;top:58px;display:flex;justify-content:space-between;align-items:center;font-size:26px;font-weight:500;color:#7B5E9C;z-index:2}}
.brand{{display:flex;align-items:center;gap:14px}} .brand img{{width:48px;height:48px}}
.dots{{position:absolute;bottom:52px;left:0;right:0;display:flex;justify-content:center;gap:12px;z-index:2}}
.dots i{{width:14px;height:14px;border-radius:7px;background:#DCD2EC}} .dots i.on{{width:40px;background:#7B5E9C}}
.ttl{{position:relative;z-index:1;text-align:center;margin-bottom:10px;flex:none}}
.body{{flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:240px}}
.nt-flag{{display:none}} .nt-flag ~ .body{{padding-bottom:110px}}
.kicker{{display:inline-block;background:#F4C97A;color:#1C1033;font-weight:700;font-size:24px;padding:8px 22px;border-radius:30px;margin-bottom:14px;letter-spacing:.3px}}
h1{{font-family:Lora;font-weight:700;font-size:62px;line-height:1.08;color:#1C1033}}
.sub{{display:inline-block;margin-top:16px;background:#FDD9D2;color:#5B2E45;font-weight:500;font-size:27px;padding:10px 26px;border-radius:32px}}
.grid{{position:relative;z-index:1;display:grid;gap:18px;margin-bottom:22px}}
.c2{{grid-template-columns:repeat(2,1fr)}} .c3{{grid-template-columns:repeat(3,1fr)}} .c4{{grid-template-columns:repeat(4,1fr)}}
.tile{{background:#FFFCF7;border:2px solid #EAE3F3;border-radius:28px;padding:22px 12px 20px;text-align:center;display:flex;flex-direction:column;align-items:center}}
.tile .nm{{font-weight:700;font-size:25px;line-height:1.15;margin-top:12px}}
.tile .note{{font-size:21px;color:#6b6478;margin-top:6px;line-height:1.2}}
.tight .tile{{padding:20px 8px 18px}} .tight .tile .nm{{font-size:22px}} .tight .tile .note{{font-size:19px}}
.bowl{{position:relative;width:calc(110px*var(--s));height:calc(74px*var(--s));flex:none}}
.bowl .food{{position:absolute;left:4%;right:4%;top:0;height:42%;border-radius:50%;
  background:radial-gradient(circle at 30% 40%,var(--dots) 0 3px,transparent 4px) 0 0/16px 12px,
             radial-gradient(circle at 70% 60%,var(--dots) 0 2px,transparent 3px) 0 0/22px 14px,var(--food);
  box-shadow:inset 0 -4px 0 rgba(0,0,0,.08)}}
.bowl .cup{{position:absolute;left:0;right:0;top:21%;bottom:0;border-radius:6px 6px 50% 50%/6px 6px 100% 100%;
  background:linear-gradient(180deg,#D9CBF3,#B9A3E6);clip-path:inset(0 0 0 0 round 0 0 60px 60px);z-index:-0}}
.bowl .food{{z-index:1}}
.tip{{position:absolute;left:64px;right:64px;bottom:104px;z-index:2;display:flex;gap:20px;align-items:center;background:#FFFCF7;border:2px solid #B7D8B5;border-radius:34px;padding:20px 30px;font-size:25px;line-height:1.3;font-weight:500}}
.tip b{{flex:none;width:52px;height:52px;border-radius:50%;background:#B7D8B5;color:#1F4A2A;display:flex;align-items:center;justify-content:center;font-size:30px}}
.rows{{display:flex;flex-direction:column;gap:18px;position:relative;z-index:1}}
.row{{display:flex;align-items:center;gap:26px;background:#FFFCF7;border:2px solid #EAE3F3;border-radius:30px;padding:22px 28px}}
.age{{width:120px;height:120px;border-radius:26px;background:#FDF0CF;display:flex;flex-direction:column;align-items:center;justify-content:center;flex:none}}
.age b{{font-family:Lora;font-size:56px;line-height:1}} .age span{{font-size:22px;font-weight:600;color:#7B5E9C}}
.rtxt .nm{{font-family:Lora;font-weight:700;font-size:32px}} .rtxt .desc{{font-size:24px;color:#3d3550;margin-top:4px}}
.eg{{display:inline-block;margin-top:10px;background:#EFEAF5;border-radius:18px;padding:6px 14px;font-size:21px;color:#4a3d62}} .eg b{{color:#7B5E9C}}
.band{{text-align:center;margin:6px 0 16px;position:relative;z-index:1}}
.band span{{display:inline-block;background:#EFEAF5;color:#7B5E9C;font-weight:700;font-size:26px;padding:8px 26px;border-radius:26px}}
.band.sm span{{font-size:24px}}
.split{{display:grid;grid-template-columns:1fr 1fr;gap:30px;position:relative;z-index:1}}
.pairs{{position:relative;z-index:1;background:#FFFCF7;border:2px solid #F4C97A;border-radius:30px;padding:20px 30px}}
.ptitle{{font-family:Lora;font-weight:700;font-size:30px;margin-bottom:10px;text-align:center}}
.pair{{display:flex;align-items:center;gap:14px;font-size:24px;padding:6px 0}} .pair b{{font-weight:700}} .pair i{{font-style:normal;color:#fff;background:#7B5E9C;width:32px;height:32px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:700}}
.rules{{display:flex;flex-direction:column;gap:16px;position:relative;z-index:1}}
.rule{{display:flex;align-items:center;gap:24px;background:#FFFCF7;border:2px solid #EAE3F3;border-radius:28px;padding:18px 28px}}
.ri{{width:76px;height:76px;flex:none;border-radius:22px;background:#EFEAF5;display:flex;align-items:center;justify-content:center;font-size:40px}}
.rule .nm{{font-family:Lora;font-weight:700;font-size:30px}} .rule .desc{{font-size:23px;color:#4a4458;margin-top:3px}}
.cover{{position:relative;z-index:1;background:#fff;border:4px solid #C9B6F2;border-radius:60px;padding:60px 60px 56px;text-align:center}}
.kicker.big{{font-size:28px}}
.hero{{font-size:96px;line-height:1.02;margin-top:6px}}
.sub.big{{font-size:30px;margin-top:24px}}
.ill{{position:absolute;z-index:1}}
.cover-bowl{{width:600px;left:60px;bottom:120px}}
.cover-baby{{width:400px;right:40px;bottom:130px}}
.swipe{{position:absolute;right:72px;bottom:110px;font-size:30px;color:#7B5E9C;font-weight:500;z-index:2}}
.cta .btn{{display:inline-block;margin-top:34px;background:#7B5E9C;color:#fff;font-weight:700;font-size:30px;padding:20px 40px;border-radius:40px}}
.cta-ill{{width:500px;left:290px;bottom:150px}}
.disc{{position:absolute;left:80px;right:80px;bottom:96px;text-align:center;font-size:21px;color:#7d7590;z-index:2}}
'''

OUT.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>'
               f'<body>{"".join(S)}</body></html>')
print('wrote', OUT, len(S), 'slides')
