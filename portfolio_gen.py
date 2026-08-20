# -*- coding: utf-8 -*-
"""صفحة البورتفوليو — ريماز برناوي"""

LINKEDIN = "https://www.linkedin.com/in/rimaz-barnawi-%D8%B1%D9%8A%D9%85%D8%A7%D8%B2-%D8%A8%D8%B1%D9%86%D8%A7%D9%88%D9%8A-5ba10236a"
EMAIL = "Rimaz.Y.Barnawi@outlook.com"
GH = "https://github.com/rimaz7schoolgirlimamu-hash"

# لإضافة رابط لاحقاً: غيّري "repo" و"site" من None إلى الرابط
P = [
 dict(n="01", t="أثر أسعار النفط على النمو غير النفطي",
      q="هل ينتقل أثر تقلبات أسعار النفط إلى القطاعات غير النفطية، وبأي أفق زمني؟",
      m="نموذج ARDL لتقدير العلاقة قصيرة وطويلة الأجل، مع اختبارات جذر الوحدة والحدود.",
      r="تقدير مُوثَّق للعلاقة، استُخدم لاحقاً كخط أساس مرجعي في مشروع التنبؤ الآني.",
      tools=["EViews", "ARDL", "سلاسل زمنية"], repo=None, site=None),
 dict(n="02", t="لوحة المؤشرات الاقتصادية الآلية",
      q="كيف تُبنى منظومة تحديث ذاتي لستة مؤشرات اقتصادية سعودية بلا تدخل يدوي؟",
      m="خط بيانات كامل: Python يسحب من المصادر الرسمية إلى Google Sheets إلى Tableau، بجدولة عبر GitHub Actions.",
      r="نظام ETL يعمل تلقائياً، عولجت فيه مشكلات هجرة IMF إلى SDMX 3.0 وحاجز WAF لموقع ساما.",
      tools=["Python", "Google Sheets API", "Tableau", "GitHub Actions"], repo=None, site=None),
 dict(n="03", t="الصحة المالية لشركات الاتصالات السعودية",
      q="كيف تُقارَن الصحة المالية لـ STC وموبايلي وزين على مؤشرات موحّدة؟",
      m="قاعدة MySQL للقوائم المالية مع VIEW يحسب ثماني نسب مالية، ثم عرض النتائج في Tableau.",
      r="مقارنة قابلة للتحديث بين الشركات الثلاث على ثماني نسب.",
      tools=["MySQL", "Tableau", "تحليل مالي"], repo=None, site=None),
 dict(n="04", t="التنبؤ الآني بنمو الناتج غير النفطي",
      q="هل تتفوق مؤشرات المدفوعات عالية التردد على الاستمرارية البسيطة في تقدير النمو قبل صدوره؟",
      m="XGBoost وBridge OLS مقابل AR(1) وRandom Walk، بتقييم expanding window على 17 تنبؤاً خارج العينة.",
      r="لم تتفوق المؤشرات على خطوط الأساس: RMSE 1.29 للنسخ الساذج مقابل 3.43 لـXGBoost. السلسلة شديدة الاستمرارية، والعينة الصغيرة تُفشل النماذج المرنة.",
      tools=["Python", "XGBoost", "scikit-learn"],
      repo=GH+"/saudi-nowcasting",
      site="https://rimaz7schoolgirlimamu-hash.github.io/saudi-nowcasting/"),
 dict(n="05", t="الإنفاق الحكومي ونمو القطاعات",
      q="هل يؤثر الإنفاق الحكومي على القطاعات غير النفطية بالتساوي، أم يضرب بعضها أقوى؟",
      m="تصميم Shift-Share بآثار ثابتة ثنائية الاتجاه على لوح متوازن (10 قطاعات × 41 فصلاً)، بوزنَي تعرض مستقلين.",
      r="لم يثبت أثر تفاضلي؛ النتيجة صامدة تحت تعريفين للتعرض ارتباطهما الرتبي 0.39. الأثر المباشر موجب لكنه صغير (0.081).",
      tools=["R (fixest)", "Stata", "بيانات لوحية"],
      repo=GH+"/panel-gov-spending",
      site="https://rimaz7schoolgirlimamu-hash.github.io/panel-gov-spending/"),
 dict(n="06", t="اقتصاديات الطاقة الشمسية في السعودية",
      q="هل تغطي أسعار المزادات المعلنة تكلفة المشروع تحت تمويل تجاري؟ وإن لم تغطِّها، ممَّ يتكوّن الفارق؟",
      m="نموذج تدفقات نقدية مخصومة (509 معادلات، 25 سنة) معايَر على 15 مشروعاً فعلياً، مع هندسة عكسية لتفكيك الفجوة.",
      r="سعر التعادل 0.150 ريال مقابل 0.067 للمزادات (2.25×)، و93% من الفجوة مفسَّرة كمياً — أكبر مساهم كلفة التمويل (29%).",
      tools=["Excel", "Python", "نمذجة مالية"],
      repo=GH+"/saudi-solar-feasibility",
      site="https://rimaz7schoolgirlimamu-hash.github.io/saudi-solar-feasibility/"),
]

cards = ""
for p in P:
    links = ""
    if p["site"]:
        links += f'<a class="lk pri" href="{p["site"]}" target="_blank" rel="noopener">اللوحة التفاعلية</a>'
    if p["repo"]:
        links += f'<a class="lk" href="{p["repo"]}" target="_blank" rel="noopener">الكود والتقرير</a>'
    if not links:
        links = '<span class="soon">قيد النشر</span>'
    tools = "".join(f'<li>{t}</li>' for t in p["tools"])
    cards += f'''<article class="proj">
  <div class="pn">{p["n"]}</div>
  <div class="pb">
    <h3>{p["t"]}</h3>
    <dl>
      <dt>السؤال</dt><dd>{p["q"]}</dd>
      <dt>المنهج</dt><dd>{p["m"]}</dd>
      <dt>النتيجة</dt><dd class="res">{p["r"]}</dd>
    </dl>
    <ul class="tools">{tools}</ul>
    <div class="links">{links}</div>
  </div>
</article>'''

html = '''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ريماز برناوي — أعمال تحليلية في الاقتصاد التطبيقي</title>
<meta name="description" content="ستة مشاريع في الاقتصاد القياسي التطبيقي والنمذجة المالية على بيانات سعودية رسمية.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Kufi+Arabic:wght@500;700&family=IBM+Plex+Sans+Arabic:wght@300;400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
:root{--limestone:#E4E7DE;--surface:#F6F7F2;--ink:#1B2A25;--muted:#6B7A70;
  --rule:#C3CABA;--panel:#2E5A63;--sun:#B8871F;
  --mono:"IBM Plex Mono",monospace;--body:"IBM Plex Sans Arabic",system-ui,sans-serif;
  --disp:"Noto Kufi Arabic",system-ui,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{background:var(--limestone);color:var(--ink);font-family:var(--body);font-weight:300;
  line-height:1.75;padding-bottom:44px}
.wrap{max-width:1000px;margin:0 auto;padding:0 22px}
a{color:inherit}

.top{border-bottom:2px solid var(--ink);padding:44px 0 20px}
.eyebrow{font-family:var(--mono);font-size:11px;letter-spacing:.18em;color:var(--muted);
  text-transform:uppercase;margin-bottom:14px}
h1{font-family:var(--disp);font-weight:700;font-size:clamp(27px,4.4vw,42px);letter-spacing:-.01em}
.role{font-family:var(--disp);font-weight:500;font-size:clamp(14px,1.9vw,17px);color:var(--panel);margin-top:8px}
.bio{font-size:15px;color:var(--muted);margin-top:16px;max-width:64ch}
.contact{display:flex;gap:10px;flex-wrap:wrap;margin-top:22px}
.contact a{font-family:var(--mono);font-size:12px;text-decoration:none;border:1px solid var(--rule);
  padding:7px 14px;background:var(--surface);transition:.15s}
.contact a:hover{border-color:var(--ink);background:var(--ink);color:var(--surface)}
.contact a:focus-visible{outline:2px solid var(--sun);outline-offset:2px}

.stats{display:flex;flex-wrap:wrap;border-top:1px solid var(--rule);margin-top:26px}
.stat{flex:1 1 130px;padding:12px 16px 12px 0;border-left:1px solid var(--rule)}
.stat:last-child{border-left:0}
.stat dt{font-family:var(--mono);font-size:10.5px;letter-spacing:.13em;color:var(--muted);text-transform:uppercase}
.stat dd{font-family:var(--mono);font-size:18px;font-weight:500;margin-top:3px}

.sect{padding:34px 0 8px}
.sh{display:flex;align-items:baseline;gap:13px;margin-bottom:26px}
.sn{font-family:var(--mono);font-size:11px;color:var(--sun);letter-spacing:.1em;
  border:1px solid var(--sun);border-radius:2px;padding:1px 6px;flex:none}
h2{font-family:var(--disp);font-weight:500;font-size:19px}

.proj{display:grid;grid-template-columns:58px 1fr;gap:18px;padding:28px 0;
  border-top:1px solid var(--rule)}
.pn{font-family:var(--mono);font-size:26px;color:var(--rule);font-weight:500;line-height:1.1}
h3{font-family:var(--disp);font-weight:500;font-size:17.5px;margin-bottom:14px;line-height:1.5}
dl{display:grid;grid-template-columns:64px 1fr;gap:7px 14px;font-size:14px}
dt{font-family:var(--mono);font-size:10.5px;letter-spacing:.1em;color:var(--muted);
  text-transform:uppercase;padding-top:5px}
dd{color:var(--ink)}
dd.res{border-right:2px solid var(--sun);padding-right:12px;background:var(--surface)}
.tools{list-style:none;display:flex;gap:7px;flex-wrap:wrap;margin:16px 0 0}
.tools li{font-family:var(--mono);font-size:11px;color:var(--muted);
  border:1px solid var(--rule);padding:2px 9px}
.links{display:flex;gap:9px;flex-wrap:wrap;margin-top:16px}
.lk{font-family:var(--mono);font-size:12px;text-decoration:none;padding:7px 14px;
  border:1px solid var(--rule);background:var(--surface);transition:.15s}
.lk:hover{border-color:var(--ink)}
.lk:focus-visible{outline:2px solid var(--sun);outline-offset:2px}
.lk.pri{background:var(--panel);color:var(--surface);border-color:var(--panel)}
.lk.pri:hover{background:var(--ink);border-color:var(--ink)}
.soon{font-family:var(--mono);font-size:11.5px;color:var(--muted)}

.note{background:var(--surface);border:1px solid var(--rule);padding:22px 24px;margin-top:34px}
.note h2{margin-bottom:10px}
.note p{font-size:14.5px;color:var(--ink);max-width:72ch}
.note p+p{margin-top:10px}

footer{border-top:1px solid var(--rule);margin-top:40px;padding-top:22px;
  font-family:var(--mono);font-size:11.5px;color:var(--muted);text-align:center;line-height:2}

@media(max-width:640px){
  .proj{grid-template-columns:1fr;gap:8px}
  .pn{font-size:20px}
  dl{grid-template-columns:1fr;gap:2px 0}
  dt{padding-top:9px}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
</style></head>
<body><div class="wrap">

<header class="top">
  <div class="eyebrow">بورتفوليو · اقتصاد تطبيقي</div>
  <h1>ريماز برناوي</h1>
  <div class="role">محللة اقتصادية — اقتصاد قياسي تطبيقي ونمذجة مالية</div>
  <p class="bio">خريجة اقتصاد أعمال من جامعة الإمام محمد بن سعود الإسلامية. أعمل على أسئلة اقتصادية سعودية ببيانات رسمية مفتوحة: من سحب البيانات وتنظيفها، إلى النمذجة القياسية والمالية، إلى عرض النتائج بصيغة قابلة للاستخدام. كل مشروع هنا قابل لإعادة الإنتاج من المصدر بتشغيل سكريبت.</p>
  <nav class="contact">
    <a href="mailto:__EMAIL__">__EMAIL__</a>
    <a href="__LINKEDIN__" target="_blank" rel="noopener">LinkedIn</a>
    <a href="__GH__" target="_blank" rel="noopener">GitHub</a>
  </nav>
  <dl class="stats">
    <div class="stat"><dt>مشاريع</dt><dd>06</dd></div>
    <div class="stat"><dt>مصادر البيانات</dt><dd>GASTAT · SAMA · MOF</dd></div>
    <div class="stat"><dt>الأدوات</dt><dd>Python · R · Stata · SQL</dd></div>
    <div class="stat"><dt>العرض</dt><dd>Tableau · Excel · Power BI</dd></div>
  </dl>
</header>

<section class="sect">
  <div class="sh"><span class="sn">المشاريع</span><h2>ستة أسئلة اقتصادية سعودية</h2></div>
  __CARDS__
</section>

<div class="note">
  <h2>ملاحظة على النتائج</h2>
  <p>ثلاثة من هذه المشاريع تنتهي بنتائج لا تدعم الفرضية الأولية: مؤشرات المدفوعات لم تتفوق على أبسط خط أساس، والأثر التفاضلي للإنفاق الحكومي لم يثبت إحصائياً، وأسعار مزادات الطاقة المتجددة لا تغطي التكلفة تحت تمويل تجاري.</p>
  <p>عُرضت هذه النتائج كما هي، مع تفسير منهجي لكل منها وقيود معلنة. التقييم في كل مشروع مصمَّم بحيث لا يسمح بتسرّب معلومات أو انتقاء مواصفة تخدم نتيجة مرغوبة — لأن قيمة التحليل في صدقه لا في اتفاقه مع التوقع.</p>
</div>

<footer>
  البيانات من مصادر رسمية مفتوحة · الكود متاح بالكامل على GitHub<br>
  آخر تحديث: 2026
</footer>

</div></body></html>'''

html = (html.replace("__CARDS__", cards).replace("__EMAIL__", EMAIL)
            .replace("__LINKEDIN__", LINKEDIN).replace("__GH__", GH))
open("/mnt/user-data/outputs/portfolio_index.html", "w").write(html)
print("ok", len(html))
