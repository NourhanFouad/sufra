# -*- coding: utf-8 -*-
import config as C
from config import page, img, label
from data_menu import CATS, SIGS
from data_site import STORY, NUMBERS, GALLERY, HOURS, VISIT


AR_D = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")


def ar_num(n):
    return str(n).translate(AR_D)


def price(p):
    return f'<span class="pr">{p}<i>ج.م</i></span>'


def menu_row(name, desc, p, tags, href=None):
    t = "".join(f'<em class="tag">{x}</em>' for x in tags)
    nm = f'<a href="{href}">{name}</a>' if href else name
    return f"""<li class="mrow">
      <div class="mline"><h4 class="mname">{nm}</h4><span class="dots"></span>{price(p)}</div>
      <p class="mdesc">{desc} {t}</p>
    </li>"""


def sig_card(d, depth):
    r = C.rel(depth)
    return f"""<a class="sig" href="{r}menu/{d['slug']}/">
      {img(d['photo'], d['alt'], '(max-width:700px) 100vw, 33vw', depth, 700)}
      <div class="sig-b">
        <h3>{d['name']}</h3>
        <p>{d['lede']}</p>
        <span class="sig-more">{d['price']} ج.م · اقرأ الحكاية</span>
      </div>
    </a>"""


def home():
    r = ""
    nums = "".join(f'<div class="num"><b>{n}</b><span>{t}</span></div>' for n, t in NUMBERS)
    sigs = "".join(sig_card(d, 0) for d in SIGS)

    # menu excerpt: first two categories, four items each
    blocks = []
    for cat in CATS[:2]:
        rows = "".join(menu_row(*it) for it in cat["items"][:4])
        blocks.append(f"""<div class="mex">
        <h3 class="mex-h">{cat['name']}</h3>
        <ul class="mlist">{rows}</ul>
      </div>""")
    mex = "".join(blocks)

    gal = "".join(
        f'<figure class="gcell">{img(n, a, "(max-width:700px) 50vw, 33vw", 0, 700)}<figcaption>{c}</figcaption></figure>'
        for n, a, c in GALLERY[:3])

    hrs = "".join(f'<div class="hrow"><span>{d}</span><span>{t}</span></div>' for d, t in HOURS)

    body = f"""
<section class="hero">
  <div class="wrap hgrid">
    <div class="hcopy">
      {label("مطبخ مصري معاصر · المعادي")}
      <h1>عيش من الفرن،<br>وسفرة بتتشارك.</h1>
      <p class="lede">مطبخ صغير في المعادي، ٣٢ كرسي وفرن طيني في آخر الصالة. مقبلات تتعمل كل صباح، مشاوي على الفحم، وقائمة قصيرة بتتغيّر مع الموسم.</p>
      <div class="hbtns">
        <a class="btn btn-solid" href="reserve/">احجز ترابيزة</a>
        <a class="btn btn-line" href="menu/">شوف المنيو</a>
      </div>
      <div class="hfacts">
        <div><b>يوميًا</b><span>١ ظهرًا – ١٢ منتصف الليل</span></div>
        <div><b>آخر طلب</b><span>١١:٣٠ مساءً</span></div>
        <div><b>الحجز</b><span>من غير ديبوزيت</span></div>
      </div>
    </div>
    <div class="hmedia">
      {img("room-warm", "صالة مطعم بإضاءة دافية وترابيزات خشب", "(max-width:900px) 100vw, 52vw", 0, 900, lazy=False, cls="hero-img")}
      <div class="hbadge"><span>مفتوح</span>النهاردة لحد ١٢</div>
    </div>
  </div>
</section>

<section class="numband"><div class="wrap nums">{nums}</div></section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      {label("النهاردة في المطبخ")}
      <h2>تلات أطباق بنفتخر بيها</h2>
      <p class="sub">كل واحد فيهم ليه حكاية، وكلهم بيتعملوا من الأول كل يوم.</p>
    </div>
    <div class="sigs">{sigs}</div>
  </div>
</section>

<section class="sec sec-menu">
  <div class="wrap mgrid">
    <div class="mintro">
      {label("المنيو")}
      <h2>قائمة قصيرة،<br>بأسعار مكتوبة.</h2>
      <p>خمس أقسام: مقبلات، من الفرن، أطباق رئيسية، حلويات، ومشروبات. مفيش رسوم مخفية ولا خدمة مضافة.</p>
      <a class="btn btn-line" href="menu/">المنيو كامل</a>
    </div>
    <div class="mcard">{mex}
      <p class="mfoot">الأسعار بالجنيه المصري · أمثلة للتوضيح في هذا العرض</p>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap story">
    <div class="simg">{img("oven", "خبّاز بيطلّع عيش من فرن طيني", "(max-width:800px) 100vw, 46vw", 0, 900)}</div>
    <div class="scopy">
      {label("عن المطبخ")}
      <h2>الفرن جزء من المكان،<br>مش ديكور.</h2>
      <p>{STORY[0]}</p>
      <p>{STORY[1]}</p>
      <a class="tlink" href="about/">اقرأ عن المطبخ والشيف</a>
    </div>
  </div>
</section>

<section class="sec sec-room">
  <div class="wrap">
    <div class="sec-head between">
      <div>{label("الصالة")}<h2>إضاءة دافية، وموسيقى واطية</h2></div>
      <a class="tlink" href="gallery/">كل الصور</a>
    </div>
    <div class="gal3">{gal}</div>
  </div>
</section>

<section class="sec sec-visit">
  <div class="wrap vgrid">
    <div>
      {label("الزيارة")}
      <h2>المعادي، شارع ٩</h2>
      <p class="sub">٧ دقايق مشي من المترو، ومكان للعربيات في الشارع الجانبي بعد ٨ بالليل.</p>
      <a class="btn btn-solid" href="visit/">الوصول والمواعيد</a>
    </div>
    <div class="hours-card"><h3>المواعيد</h3>{hrs}
      <p class="hfine">الحجز بيتم من ١ ظهرًا لـ ١١ مساءً، كل نص ساعة.</p>
    </div>
  </div>
</section>

<section class="cta-band">
  <div class="wrap cta-in">
    <h2>ترابيزة لعشا النهاردة؟</h2>
    <p>اختار الوقت وعدد الأفراد، وهنجهّزلك رسالة التأكيد.</p>
    <a class="btn btn-cream" href="reserve/">احجز ترابيزة</a>
  </div>
</section>
"""
    page("", "سُفرة — مطبخ مصري معاصر في المعادي، القاهرة",
         "مطبخ مصري معاصر في المعادي: عيش من فرن طيني، مقبلات تتعمل كل صباح، مشاوي على الفحم، وحجز ترابيزة من غير ديبوزيت.",
         0, body)


def menu_index():
    r = ""
    nav = "".join(f'<a href="#{c["slug"]}">{c["name"]}</a>' for c in CATS)
    secs = []
    for i, cat in enumerate(CATS):
        rows = "".join(menu_row(*it) for it in cat["items"])
        photo = f'<div class="cphoto">{img(cat["photo"], cat["name"], "(max-width:800px) 100vw, 30vw", 1, 700)}</div>'
        secs.append(f"""<section class="mcat" id="{cat['slug']}">
      <div class="mcat-h">
        <div class="mcat-t"><h2>{cat['name']}</h2><span class="mcat-n">{ar_num(len(cat['items']))} أطباق</span></div>
        <p>{cat['note']}</p>
      </div>
      <div class="mcat-b">
        <ul class="mlist wide">{rows}</ul>
        {photo}
      </div>
    </section>""")
    body = f"""
<section class="phead">
  <div class="wrap">
    {label("القائمة")}
    <h1>المنيو</h1>
    <p class="lede">خمس أقسام، أطباق بتتعمل كل يوم من الأول. الأسعار بالجنيه المصري، ومفيش خدمة مضافة.</p>
    <div class="chips">{nav}</div>
  </div>
</section>
<div class="wrap mwrap">
  {"".join(secs)}
  <div class="mnote">
    <h3>ملاحظات</h3>
    <p>الأطباق النباتية معلّمة بكلمة «نباتي». الأطباق الموسمية بتتوفر في وقتها بس. لو عندك حساسية من حاجة، قولها للويتر قبل الطلب.</p>
    <p class="fine">الأطباق والأسعار أمثلة توضيحية في هذا العرض، مش قائمة مطعم حقيقي.</p>
  </div>
</div>
<section class="cta-band">
  <div class="wrap cta-in">
    <h2>عجبتك حاجة من القائمة؟</h2>
    <p>احجز ترابيزة واختار الوقت اللي يناسبك.</p>
    <a class="btn btn-cream" href="../reserve/">احجز ترابيزة</a>
  </div>
</section>
"""
    page("menu/", "المنيو — سُفرة", "قائمة سُفرة كاملة: مقبلات، من الفرن البلدي، أطباق رئيسية، حلويات ومشروبات، بأسعار مكتوبة.",
         1, body, trail=[("المنيو", "")], og_img="assets/img/mezze-1200.jpg")


def sig_page(d):
    idx = [s["slug"] for s in SIGS].index(d["slug"])
    nxt = SIGS[(idx + 1) % len(SIGS)]
    tags = "".join(f'<em class="tag">{x}</em>' for x in d["tags"])
    paras = "".join(f"<p>{p}</p>" for p in d["story"])
    ings = "".join(f"<li>{i}</li>" for i in d["ingredients"])
    body = f"""
<article class="dish">
  <div class="dhero">
    {img(d['photo'], d['alt'], "100vw", 2, 1200, lazy=False, cls="dimg")}
    <div class="dhero-in wrap">
      {label(d['kicker'])}
      <h1>{d['name']}</h1>
      <p class="dlede">{d['lede']}</p>
    </div>
  </div>
  <div class="wrap dgrid">
    <div class="dcopy">{paras}
      <h3>المكوّنات</h3>
      <ul class="ings">{ings}</ul>
    </div>
    <aside class="dside">
      <div class="dprice"><span>السعر</span><b>{d['price']} <i>ج.م</i></b></div>
      <div class="drow"><span>التحضير</span><b>{d['time']}</b></div>
      <div class="drow"><span>معاه</span><b>{d['pair']}</b></div>
      {f'<div class="dtags">{tags}</div>' if tags else ''}
      <a class="btn btn-solid btn-wide" href="../../reserve/">احجز ترابيزة</a>
      <a class="btn btn-line btn-wide" href="../">رجوع للمنيو</a>
    </aside>
  </div>
  <div class="wrap dnext">
    <a href="../{nxt['slug']}/">
      {img(nxt['photo'], nxt['alt'], "120px", 2, 700, cls="dnimg")}
      <span class="dnc"><span>الطبق اللي بعده</span><b>{nxt['name']}</b></span>
      <span class="dnar">←</span>
    </a>
  </div>
</article>
"""
    page(f"menu/{d['slug']}/", f"{d['name']} — منيو سُفرة",
         d["lede"], 2, body,
         trail=[("المنيو", "menu/"), (d["name"], "")],
         og_img=f"assets/img/{d['photo']}-1200.jpg")
