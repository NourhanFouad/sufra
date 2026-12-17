# -*- coding: utf-8 -*-
import config as C
from config import page, img, label
from data_site import STORY, NUMBERS, CHEF, VALUES, GALLERY, HOURS, VISIT, RESERVE_STEPS, POLICY, FAQ, EN
from data_menu import CATS


def about():
    nums = "".join(f'<div class="num"><b>{n}</b><span>{t}</span></div>' for n, t in NUMBERS)
    paras = "".join(f"<p>{p}</p>" for p in STORY)
    chef_p = "".join(f"<p>{p}</p>" for p in CHEF["paras"])
    vals = "".join(f'<div class="val"><h3>{t}</h3><p>{d}</p></div>' for t, d in VALUES)
    body = f"""
<section class="phead">
  <div class="wrap">
    {label("عن المطبخ")}
    <h1>مطبخ صغير،<br>بيشتغل على راحته.</h1>
    <p class="lede">سُفرة فتحت بـ ٣٢ كرسي وفرن طيني. القائمة قصيرة عن قصد، وبتتغيّر مع الموسم.</p>
  </div>
</section>
<div class="wrap">
  <div class="wide-img">{img("feast", "سفرة مليانة أطباق مقبلات وأيادي بتتشارك", "100vw", 1, 1200)}</div>
</div>
<section class="sec">
  <div class="wrap twocol">
    <div class="tc-l">{label("الحكاية")}<h2>من مطبخ البيت لصالة في المعادي</h2></div>
    <div class="tc-r">{paras}</div>
  </div>
</section>
<section class="numband"><div class="wrap nums">{nums}</div></section>
<section class="sec">
  <div class="wrap chef">
    <figure class="chef-img">{img(CHEF['photo'], CHEF['alt'], "(max-width:800px) 100vw, 42vw", 1, 900)}<figcaption>من المطبخ: تجهيز طبق قبل ما يخرج للصالة</figcaption></figure>
    <div class="chef-copy">
      {label(CHEF['role'])}
      <h2>{CHEF['name']}</h2>
      {chef_p}
      <p class="fine">اسم الشيف جزء من المحتوى التوضيحي في هذا العرض.</p>
    </div>
  </div>
</section>
<section class="sec sec-alt">
  <div class="wrap">
    <div class="sec-head">{label("طريقة الشغل")}<h2>أربع حاجات مش بنتنازل عنها</h2></div>
    <div class="vals">{vals}</div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head between">
      <div>{label("المكان")}<h2>الصالة والفرن</h2></div>
      <a class="tlink" href="../gallery/">كل الصور</a>
    </div>
    <div class="gal2">
      <figure class="gcell">{img("oven", "خبّاز بيطلّع عيش من فرن طيني", "(max-width:700px) 100vw, 50vw", 1, 900)}<figcaption>الفرن الطيني، الدفعة التانية بعد العصر</figcaption></figure>
      <figure class="gcell">{img("room-dark", "زاوية هادية في الصالة", "(max-width:700px) 100vw, 50vw", 1, 900)}<figcaption>زاوية هادية في آخر الصالة</figcaption></figure>
    </div>
  </div>
</section>
<section class="cta-band">
  <div class="wrap cta-in"><h2>تعالى شوف بنفسك</h2><p>الحجز من غير ديبوزيت، والإلغاء مجاني.</p><a class="btn btn-cream" href="../reserve/">احجز ترابيزة</a></div>
</section>
"""
    page("about/", "عن المطبخ — سُفرة", "حكاية سُفرة: مطبخ مصري معاصر في المعادي، فرن طيني، قائمة قصيرة بتتغيّر مع الموسم، والشيف هدى عبد الرحمن.",
         1, body, trail=[("عن المطبخ", "")], og_img="assets/img/feast-1200.jpg")


def visit():
    hrs = "".join(f'<div class="hrow"><span>{d}</span><span>{t}</span></div>' for d, t in HOURS)
    vis = "".join(f'<div class="vinfo"><h3>{t}</h3><p>{d}</p></div>' for t, d in VISIT)
    pol = "".join(f'<div class="pol"><h3>{t}</h3><p>{d}</p></div>' for t, d in POLICY)
    faq = "".join(f'<details class="qa"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
    body = f"""
<section class="phead">
  <div class="wrap">
    {label("الزيارة")}
    <h1>الوصول والمواعيد</h1>
    <p class="lede">المعادي، ٩ شارع ٩. مفتوح يوميًا من ١ ظهرًا، وآخر طلب ١١:٣٠ مساءً.</p>
  </div>
</section>
<div class="wrap">
  <div class="wide-img">{img("terrace", "تراس المطعم باللمبات الصغيرة بعد المغرب", "100vw", 1, 1200)}</div>
</div>
<section class="sec">
  <div class="wrap vgrid2">
    <div class="hours-card big"><h3>المواعيد</h3>{hrs}
      <p class="hfine">الجمعة بنفتح ٢ ظهرًا، والمطبخ بيقفل ١١:٣٠ مساءً.</p>
    </div>
    <div class="vlist">{vis}</div>
  </div>
</section>
<section class="sec sec-alt">
  <div class="wrap">
    <div class="sec-head">{label("قبل ما تيجي")}<h2>الحجز والإلغاء</h2></div>
    <div class="pols">{pol}</div>
  </div>
</section>
<section class="sec">
  <div class="wrap faqwrap">
    <div class="sec-head">{label("أسئلة")}<h2>أسئلة بتتكرر</h2></div>
    <div class="qalist">{faq}</div>
  </div>
</section>
<section class="cta-band">
  <div class="wrap cta-in"><h2>جاهز تحجز؟</h2><p>اختار الوقت وهنجهّزلك رسالة التأكيد.</p><a class="btn btn-cream" href="../reserve/">احجز ترابيزة</a></div>
</section>
"""
    page("visit/", "الزيارة والمواعيد — سُفرة", "عنوان سُفرة في المعادي، مواعيد العمل، الوصول بالمترو، الحجز والإلغاء، وأسئلة متكررة.",
         1, body, trail=[("الزيارة", "")], og_img="assets/img/terrace-1200.jpg")


AR_D = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")


def ar_time(v):
    h, m = [int(x) for x in v.split(":")]
    part = "صباحًا" if h < 12 else ("ظهرًا" if h == 12 else ("بعد الظهر" if h < 17 else "مساءً"))
    h12 = h % 12 or 12
    hh = str(h12).translate(AR_D)
    mm = (":" + str(m).translate(AR_D).rjust(2, "٠")) if m else ""
    return f"{hh}{mm} {part}"


def reserve():
    steps = "".join(f'<div class="step"><b>{n}</b><h3>{t}</h3><p>{d}</p></div>' for n, t, d in RESERVE_STEPS)
    pol = "".join(f'<div class="pol"><h3>{t}</h3><p>{d}</p></div>' for t, d in POLICY[:2])
    times = ["13:00", "13:30", "14:00", "14:30", "15:00", "17:00", "17:30", "18:00", "18:30",
             "19:00", "19:30", "20:00", "20:30", "21:00", "21:30", "22:00", "22:30", "23:00"]
    tops = "".join(f'<option value="{t}">{ar_time(t)}</option>' for t in times)
    parties = "".join(f'<option value="{n}">{str(n).translate(AR_D)}</option>' for n in range(1, 9))
    body = f"""
<section class="phead">
  <div class="wrap">
    {label("حجز")}
    <h1>احجز ترابيزة</h1>
    <p class="lede">اختار اليوم والوقت وعدد الأفراد. في النسخة الحقيقية بتوصل رسالة واتساب بتأكيد الحجز؛ هنا بتظهر معاينة على الشاشة ومش بيتبعت حاجة.</p>
  </div>
</section>
<section class="sec">
  <div class="wrap rgrid">
    <div class="rform-wrap">
      <form class="rform" id="rform" novalidate>
        <div class="frow">
          <label>الاسم<input type="text" name="name" id="f-name" placeholder="الاسم الأول" autocomplete="name" required></label>
          <label>رقم الموبايل<input type="tel" name="phone" id="f-phone" placeholder="01xxxxxxxxx" inputmode="numeric" autocomplete="tel" required></label>
        </div>
        <div class="frow">
          <label>اليوم<input type="date" name="date" id="f-date" required></label>
          <label>الوقت<select name="time" id="f-time">{tops}</select></label>
        </div>
        <div class="frow">
          <label>عدد الأفراد<select name="party" id="f-party">{parties}</select></label>
          <label>المناسبة (اختياري)<select name="occ" id="f-occ">
            <option value="">من غير مناسبة</option>
            <option>عيد ميلاد</option>
            <option>عشا عمل</option>
            <option>ذكرى</option>
            <option>عيلة</option>
          </select></label>
        </div>
        <label class="full">ملاحظات (اختياري)<textarea name="notes" id="f-notes" rows="2" placeholder="ترابيزة في التراس، كرسي أطفال، حساسية من حاجة…"></textarea></label>
        <button type="button" class="btn btn-solid btn-wide" id="rpreview">جهّز رسالة التأكيد</button>
        <p class="ferr" id="ferr" role="alert" hidden></p>
      </form>
      <div class="preview" id="preview" hidden>
        <div class="pv-head"><span>معاينة الرسالة</span><em>مش بيتبعت حاجة من هنا</em></div>
        <div class="bubble" id="bubble"></div>
        <p class="pv-note">دي الرسالة اللي بتوصل على واتساب في النسخة الحقيقية. في العرض ده بتظهر على الشاشة بس.</p>
      </div>
    </div>
    <aside class="rside">
      <h3>إزاي الحجز بيشتغل</h3>
      <div class="steps">{steps}</div>
      <div class="policies">{pol}</div>
      <p class="fine">النموذج تجريبي: مفيش بيانات بتتخزن أو بتتبعت.</p>
    </aside>
  </div>
</section>
"""
    page("reserve/", "حجز ترابيزة — سُفرة", "احجز ترابيزة في سُفرة: اختار اليوم والوقت وعدد الأفراد، وشوف معاينة رسالة التأكيد.",
         1, body, trail=[("حجز ترابيزة", "")], og_img="assets/img/room-table-1200.jpg")


def gallery():
    cells = "".join(
        f'<figure class="gcell">{img(n, a, "(max-width:700px) 100vw, 33vw", 1, 700)}<figcaption>{c}</figcaption></figure>'
        for n, a, c in GALLERY)
    body = f"""
<section class="phead">
  <div class="wrap">
    {label("الصور")}
    <h1>المكان والأكل</h1>
    <p class="lede">صور من الصالة والتراس والفرن، وأطباق من القائمة. الصور توضيحية في هذا العرض.</p>
  </div>
</section>
<section class="sec">
  <div class="wrap gal-grid">{cells}</div>
  <div class="wrap"><p class="fine center">الصور من Pexels، وتستخدم هنا للتوضيح. أسماء المصورين في ملف README على GitHub.</p></div>
</section>
<section class="cta-band">
  <div class="wrap cta-in"><h2>تعالى في وقت هادي</h2><p>من ٥ لـ ٧ مساءً المكان بيكون أهدى.</p><a class="btn btn-cream" href="../reserve/">احجز ترابيزة</a></div>
</section>
"""
    page("gallery/", "الصور — سُفرة", "صور صالة سُفرة والتراس والفرن والأطباق.",
         1, body, trail=[("الصور", "")], og_img="assets/img/room-warm-1600.jpg")


def en_page():
    facts = "".join(f'<div class="efact"><b>{k}</b><span>{v}</span></div>' for k, v in EN["facts"])
    secs = "".join(f'<div class="esec"><h3>{t}</h3><p>{d}</p></div>' for t, d in EN["sections"])
    cats = "".join(f'<li><b>{c["name"]}</b> — {len(c["items"])} dishes</li>' for c in CATS)
    paras = "".join(f"<p>{p}</p>" for p in EN["about"])
    body = f"""
<section class="phead">
  <div class="wrap">
    {label("Portfolio demo · Cairo")}
    <h1>Sufra</h1>
    <p class="lede">{EN['lede']}</p>
    <div class="hbtns"><a class="btn btn-solid" href="../reserve/">Book a table</a><a class="btn btn-line" href="../menu/">See the menu</a></div>
  </div>
</section>
<div class="wrap"><div class="wide-img">{img("room-warm", "Warm dining room with wooden tables", "100vw", 1, 1200)}</div></div>
<section class="sec">
  <div class="wrap efacts">{facts}</div>
</section>
<section class="sec">
  <div class="wrap twocol">
    <div class="tc-l">{label("About")}<h2>A small room, a short menu</h2></div>
    <div class="tc-r">{paras}</div>
  </div>
</section>
<section class="sec sec-alt">
  <div class="wrap esecs">{secs}
    <div class="esec"><h3>On the menu</h3><ul class="elist">{cats}</ul></div>
  </div>
</section>
<section class="cta-band">
  <div class="wrap cta-in"><h2>This is a demo site</h2><p>The restaurant is invented. Nothing here books, sends or charges.</p><a class="btn btn-cream" href="../menu/">Browse the menu</a></div>
</section>
"""
    page("en/", EN["title"], "Sufra: a fictional modern Egyptian kitchen in Maadi, Cairo. Portfolio demo with menu, hours, gallery and a reservation preview.",
         1, body, trail=[("English", "")], lang="en", og_img="assets/img/room-warm-1600.jpg")


def notfound():
    body = """
<section class="phead nf">
  <div class="wrap">
    <p class="label">٤٠٤</p>
    <h1>الصفحة مش موجودة</h1>
    <p class="lede">يمكن اللينك قديم أو فيه غلطة. جرّب من هنا:</p>
    <div class="hbtns"><a class="btn btn-solid" href="./">الرئيسية</a><a class="btn btn-line" href="menu/">المنيو</a></div>
  </div>
</section>
"""
    page("404.html", "الصفحة مش موجودة — سُفرة", "الصفحة غير موجودة.", 0, body, base=True)
