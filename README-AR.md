# دليل موقع Deathcoders Studio على GitHub Pages

صفحة هبوط إنجليزية كاملة، متجاوبة، بهوية الشعار الداكنة، وجميع الخطوط والصور مضمّنة داخل ملف واحد. الموقع منشور مجانًا عبر GitHub Pages، وكامل ملفات المصدر موجودة في المستودع.

> **الموقع منشور الآن:** https://mahmoud-lsayed.github.io/
> **المستودع:** https://github.com/Mahmoud-Lsayed/Mahmoud-Lsayed.github.io
> منشور عبر GitHub Pages من الفرع `main` (المجلد الجذر `/`) ومتاح للجميع دون تسجيل دخول.
>
> **نسخة احتياطية على Google Sites:** https://sites.google.com/view/deathcoders-studio

![معاينة الصفحة](preview.jpg)

---

## الملفات في المستودع

| الملف | الاستخدام |
|---|---|
| `index.html` | **الصفحة الجاهزة التي يعرضها GitHub Pages** — ملف واحد يحتوي كل شيء (≈ 438 كيلوبايت). |
| `src/` | ملفات المصدر القابلة للتعديل: `head_open.html`، `body-top.html`، `body-mid.html`، `body-end.html`، وملفات التنسيق `styles-*.css`، والخطوط `fonts/*.woff2`. |
| `assets/` | الشعارات والأيقونات الأصلية بمقاسات وصيغ مختلفة (PNG / WebP / ICO). |
| `build.py` | سكربت إعادة البناء: يجمع `src/` و`assets/` ويضمّن الخطوط والشعارات ثم يولّد `index.html` و`Deathcoders-Studio.html`. |
| `Deathcoders-Studio.html` | نسخة مطابقة تمامًا من `index.html` تُستخدم للنسخة الاحتياطية على Google Sites. |
| `section-bg.png` | صورة خلفية صلبة 32×32 بلون `#050b14` تُستخدم كخلفية للقسم في Google Sites. |
| `preview.jpg` | معاينة سريعة للصفحة. |
| `app-ads.txt` | **ملف مطلوب في جذر الموقع لتفعيل التحقق من AdMob — لا تعدّله ولا تحذفه.** |
| `README.md` | وصف مختصر بالإنجليزية للمستودع. |
| `README-AR.md` | هذا الدليل. |
| `FONT-LICENSES.txt` | تراخيص الخطوط (SIL Open Font License). |
| `.nojekyll` | ملف فارغ يجعل GitHub Pages يقدّم الملفات كما هي دون معالجة Jekyll. |

> **مهم:** لا تفتح `index.html` في Word أو محرر نصوص غني (Rich Text) لأنه قد يفسد الترميز. للتعديل استخدم Notepad أو VS Code أو محرر GitHub.

`app-ads.txt` متاح على الرابط: https://mahmoud-lsayed.github.io/app-ads.txt ومحتواه الحالي:

```text
google.com, pub-8524519710200928, DIRECT, f08c47fec0942fa0
```

---

## كيف يعمل النشر على GitHub Pages؟

- المستودع `Mahmoud-Lsayed/Mahmoud-Lsayed.github.io` يحمل اسم صفحة GitHub Pages الشخصية، لذلك يُنشر الموقع على `https://mahmoud-lsayed.github.io/` مباشرة.
- الإعدادات: **Settings ← Pages ← Build and deployment**: المصدر **Deploy from a branch** ← الفرع `main` ← المجلد `/(root)`.
- GitHub Pages لا يشغّل `build.py`؛ هو يقدّم `index.html` الجاهز فقط. لذلك **بعد أي تعديل على `src/` يجب تشغيل `build.py` ثم رفع `index.html` المحدّث**.
- ملف `app-ads.txt` يُقدَّم من الجذر كما هو، ولا علاقة له بعملية البناء.
- بعد كل Commit انتظر من دقيقة إلى دقيقتين ثم حدّث الصفحة (Ctrl+F5).

---

## تعديل المحتوى وإعادة النشر

### الطريقة الآمنة (تعديل المصدر ثم إعادة البناء) — مُفضّلة

1. نزّل المستودع على جهازك (أو افتح نسخة محلية من مجلد المشروع):
   ```bash
   git clone https://github.com/Mahmoud-Lsayed/Mahmoud-Lsayed.github.io.git
   ```
   أو من صفحة GitHub: **Code ← Download ZIP**.
2. عدّل النصوص في:
   - `src/body-top.html` — الهيرو وشريط القدرات.
   - `src/body-mid.html` — الخدمات وقسم اللغتين وطريقة العمل.
   - `src/body-end.html` — الاستوديو والتواصل والفوتر.
3. شغّل من داخل مجلد المشروع:
   ```bash
   python build.py
   ```
   سيعيد بناء الملفين `index.html` و`Deathcoders-Studio.html` مع تضمين الخطوط والشعارات تلقائيًا.
4. ارفع `index.html` المحدّث إلى جذر المستودع على GitHub، مع رفع ملفات `src/` التي عدّلتها لتبقى متزامنة:
   - **من الموقع:** افتح المستودع ← **Add file ← Upload files** ← اسحب الملفات ← **Commit changes**. (سيستبدل `index.html` القديم تلقائيًا لأن الاسم نفسه.)
   - **أو بالأوامر:**
     ```bash
     git add index.html Deathcoders-Studio.html src
     git commit -m "Update landing page content"
     git push origin main
     ```
5. انتظر دقيقة إلى دقيقتين، ثم افتح https://mahmoud-lsayed.github.io/ وحدّث الصفحة للتأكد.

### تعديل سريع من متصفح GitHub (بدون Python)

- افتح `index.html` في المستودع ← أيقونة القلم (**Edit this file**) ← عدّل النص الإنجليزي المطلوب ← **Commit changes**.
- **لا تلمس** الأسطر الطويلة التي تبدأ بـ `data:` أو `url(data:...)` أو محتوى `<style>` و`<script>`؛ فهي الخطوط والشعارات والتنسيقات والأكواد المضمّنة.
- هذا مناسب لتغيير نص بسيط فقط. أي تعديل كبير أو تعديل على `src/` يتطلب إعادة البناء بـ `build.py` ثم رفع `index.html` الجديد، وإلا ستُفقد التعديلات المباشرة على `index.html` في أول إعادة بناء لاحقة من المصدر.

### تغيير الألوان أو الخطوط

- الألوان كلها متغيرات في بداية `src/styles-base.css` داخل `:root` (مثل `--bg` و`--cyan` و`--blue`).
- الخطوط مضمّنة في `src/fonts/`. استبدالها يتطلب تعديل `@font-face` في `src/styles-base.css` و`build.py`.

### تغيير البريد الإلكتروني

ابحث عن `death.coders@gmail.com` في ملفات `src/body-*.html` واستبدله، ثم أعد البناء وارفع `index.html`. (يظهر في الأزرار، والفوتر، ورابط mailto.)

### تغيير النطاق (اختياري)

- إن أردت رابطًا مخصصًا مثل `deathcoders.com`: أضف ملفًا باسم `CNAME` في جذر المستودع يحتوي اسم النطاق، ثم اضبط سجلات DNS حسب تعليمات GitHub من **Settings ← Pages ← Custom domain**، وفعّل **Enforce HTTPS**.

---

## النسخة الاحتياطية على Google Sites

الموقع القديم ما زال منشورًا كنسخة احتياطية على:
https://sites.google.com/view/deathcoders-studio

- **GitHub Pages هو الموقع الأساسي الآن**، وGoogle Sites مجرد نسخة احتياطية يمكن إبقاؤها أو إيقافها لاحقًا.
- لتحديث نسخة Google Sites عند الحاجة: بعد تشغيل `python build.py` استخدم `Deathcoders-Studio.html` (نسخة طبق الأصل من `index.html`) عبر **Insert ← Embed ← Embed code** في محرر Google Sites، مع `section-bg.png` خلفيةً للقسم و`assets/app-icon-512.png` كأيقونة للموقع، ثم **Publish**.
- لا تحتاج إلى تعديل Google Sites إذا كنت تستخدم GitHub Pages فقط.

---

## حل المشكلات

| المشكلة | الحل |
|---|---|
| الموقع لا يظهر أو يظهر 404 بعد التعديل | انتظر 1–2 دقيقة، وتأكد أن `index.html` مرفوع في **جذر** الفرع `main` وليس داخل مجلد، ثم حدّث بـ Ctrl+F5. |
| الصفحة تظهر بنسخة قديمة | حدّث المخزن مؤقتًا (Ctrl+Shift+R) أو جرّب نافذة خاصة، وتأكد من وجود آخر Commit في المستودع. |
| `app-ads.txt` لا يظهر | يجب أن يبقى في الجذر باسمه الدقيق `app-ads.txt` (حروف صغيرة) دون تعديل محتواه. تحقق من https://mahmoud-lsayed.github.io/app-ads.txt |
| الخطوط تظهر مختلفة | بعض إضافات الخصوصية تحجب خطوط `data:`. جرّب نافذة خاصة أو متصفحًا آخر؛ جميع الخطوط مضمّنة ولا تحتاج إنترنت. |
| زر **Copy email** لا ينسخ | بعض المتصفحات تمنع الوصول إلى الحافظة. البريد ظاهر ويمكن تحديده ونسخه يدويًا، ورابط `mailto` يعمل. |
| ظهرت رسالة `WARNING: placeholder not found` عند البناء | تأكد أنك تشغّل `build.py` من داخل مجلد المشروع كاملًا مع وجود `src/` و`assets/` وملف `src/fonts/sora.woff2`. |
| هل أعدّل `index.html` أم `src/`؟ | عدّل `src/` ثم أعد البناء. التعديل المباشر في `index.html` مقبول للنصوص القصيرة فقط، ويُفضّل دائماً إبقاء `src/` متزامنًا معه. |

---

## ملاحظات تقنية

- **الحجم:** 448,732 بايت (≈ 438 كيلوبايت) لملف HTML واحد. كل شيء داخله: 3 خطوط WOFF2، شعاران WebP، أيقونة، CSS، JavaScript.
- **بلا طلبات خارجية:** لا Google Fonts، ولا صور من CDN، ولا مكتبات. يعمل الملف حتى بفتحه محليًا.
- **الاستضافة:** GitHub Pages (ملفات ثابتة عبر HTTPS) — لا حاجة إلى خادم أو بناء على GitHub.
- **إعادة البناء:** تشغيل `python build.py` من المصادر يعطي نفس `index.html` تمامًا (نفس البصمة SHA-256).
- **التجاوب:** تم اختباره من 320 بكسل إلى 1920 بكسل، دون تمرير أفقي.
- **الوصولية:** تم فحصه آليًا بـ axe (WCAG 2.1 AA + أفضل الممارسات) — لا مخالفات، مع دعم `prefers-reduced-motion` وروابط تجاوز إلى المحتوى.
- **التفاعل:** قائمة جوال، تمرير سلس، تأثير ميلان لطيف، ظهور تدريجي للعناصر، وزر نسخ بريد مع بديل `mailto`.
- **الروابط:** جميع أزرار «Start a project» و«Say hello» تفتح البريد `death.coders@gmail.com` برسالة جاهزة.

---

## قائمة تحقق سريعة

- [x] الموقع منشور على GitHub Pages ويعمل على https://mahmoud-lsayed.github.io/
- [x] `index.html` موجود في جذر الفرع `main`.
- [x] `app-ads.txt` موجود في الجذر دون تعديل ويعمل على `/app-ads.txt`.
- [x] ملفات المصدر `src/` و`assets/` و`build.py` مرفوعة في المستودع.
- [x] تم التحقق من أن إعادة البناء من المصادر تطابق `index.html` المنشور.
- [x] النسخة الاحتياطية على Google Sites ما زالت تعمل.
- [ ] جرّب تحديث نص بسيط بالطريقة الموضحة أعلاه للتأكد من سير العمل.
- [ ] تأكد من أن أزرار البريد تفتح `death.coders@gmail.com` من جهاز آخر.

---

## English quick summary

The landing page is live at **https://mahmoud-lsayed.github.io/** via GitHub Pages (repo `Mahmoud-Lsayed/Mahmoud-Lsayed.github.io`, branch `main`, root folder). `index.html` is a single self-contained file; the editable sources live in `src/` and `assets/`. To update: edit files in `src/`, run `python build.py`, and upload/commit the regenerated `index.html` (together with the changed `src/` files). GitHub Pages does not run `build.py` itself.

`app-ads.txt` sits at the repository root and must stay untouched so it remains reachable at https://mahmoud-lsayed.github.io/app-ads.txt. The previous Google Sites site remains available as a backup at https://sites.google.com/view/deathcoders-studio; rebuilds also refresh `Deathcoders-Studio.html` for that purpose.

Contact: **death.coders@gmail.com**
