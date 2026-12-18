# Before / After Examples

Every count below was measured, not estimated.
Method: character count = Python `len(text)` on the exact string shown,
counted by `scripts/count_chars.py`. Recount any pair yourself:

    python3 scripts/count_chars.py "<before>" "<after>"

## 1. Filler removed, answer first

**Before (177 characters):**

> في الحقيقة، من المهم أن نلاحظ أن الاجتماع الذي كان من المقرر عقده يوم الثلاثاء القادم قد تم تأجيله إلى يوم الخميس، وذلك بسبب ظروف طارئة، وسوف نعلمكم بالتفاصيل لاحقا إن شاء الله.

**After (63 characters):**

> تأجل الاجتماع من الثلاثاء إلى الخميس لظرف طارئ. التفاصيل لاحقا.

Difference: 114 characters (64.4% of before, measured).

## 2. Negation preserved

**Before (97 characters):**

> أود أن أوضح لكم أن هذا العرض لا يشمل تكاليف الشحن، ولن يتم إرسال الطلب قبل تأكيد الدفع بشكل كامل.

**After (57 characters):**

> العرض لا يشمل الشحن. لن يرسل الطلب قبل تأكيد الدفع كاملا.

Difference: 40 characters (41.2% of before, measured).

## 3. Numbers, date, amount preserved

**Before (135 characters):**

> يسرنا أن نعلمكم بأن المبلغ المستحق هو 1,250 دولار، ويجب سداده في موعد أقصاه 15 ديسمبر 2026، وإلا سيتم تطبيق غرامة تأخير قدرها 5 بالمئة.

**After (74 characters):**

> المستحق 1,250 دولار. السداد قبل 15 ديسمبر 2026، وإلا غرامة تأخير 5 بالمئة.

Difference: 61 characters (45.2% of before, measured).

## 4. Arabic-Indic digits converted to 0-9

**Before (77 characters):**

> لقد تم استلام طلبكم رقم ٤٥٦٧ بتاريخ ٢٠٢٦-١٢-١٥، وسيصلكم الرد خلال ٣ أيام عمل.

**After (57 characters):**

> استلم الطلب 4567 بتاريخ 2026-12-15. الرد خلال 3 أيام عمل.

Difference: 20 characters (26.0% of before, measured).

## 5. Tashkeel removed

**Before (104 characters):**

> إِنَّ الْعِلْمَ نُورٌ يَهْدِي صَاحِبَهُ إِلَى طَرِيقِ الْحَقِّ وَالصَّوَابِ فِي كُلِّ زَمَانٍ وَمَكَانٍ.

**After (35 characters):**

> العلم نور يهدي صاحبه إلى طريق الحق.

Difference: 69 characters (66.3% of before, measured).

## 6. Tatweel removed

**Before (91 characters):**

> هذا المنتج ممتــــاز جداااا وننصح به بشــــدة لكل من يبحث عن الجودة العالية والسعر المناسب.

**After (56 characters):**

> المنتج ممتاز. ننصح به لمن يبحث عن جودة عالية وسعر مناسب.

Difference: 35 characters (38.5% of before, measured).

## 7. Code and path preserved verbatim

**Before (140 characters):**

> لكي تتمكن من تشغيل البرنامج، يجب عليك أولا أن تنفذ الأمر التالي في الطرفية: python3 ~/workspace/app/main.py ثم تنتظر حتى تظهر رسالة التأكيد.

**After (58 characters):**

> شغل: python3 ~/workspace/app/main.py وانتظر رسالة التأكيد.

Difference: 82 characters (58.6% of before, measured).

## 8. Error message preserved verbatim

**Before (123 characters):**

> عند محاولة الاتصال ظهرت رسالة الخطأ التالية: "Connection refused: port 8206"، وهذا يعني أن الخادم غير مشغل في الوقت الحالي.

**After (60 characters):**

> ظهر الخطأ: "Connection refused: port 8206". الخادم غير مشغل.

Difference: 63 characters (51.2% of before, measured).

## 9. Condition and exception preserved

**Before (130 characters):**

> يمكنك استرجاع المبلغ كاملا بشرط أن يتم الإلغاء قبل 48 ساعة من الموعد، ما عدا رسوم الحجز البالغة 20 دولارا فهي غير قابلة للاسترجاع.

**After (67 characters):**

> استرجاع كامل بشرط الإلغاء قبل 48 ساعة، ما عدا رسوم الحجز 20 دولارا.

Difference: 63 characters (48.5% of before, measured).

## 10. Derja in, short Derja out

**Before (113 characters):**

> راني حاب نقولك بلي الخدمة كملت اليوم، بصح مازال خاصنا نراجعو الأرقام مليح قبل ما نبعثوها للزبون غدوة إن شاء الله.

**After (48 characters):**

> الخدمة كملت. نراجعو الأرقام قبل ما نبعثوها غدوة.

Difference: 65 characters (57.5% of before, measured).

## 11. Warning preserved

**Before (122 characters):**

> تنبيه مهم جدا: لا تقم أبدا بإيقاف الجهاز أثناء عملية التحديث، لأن ذلك قد يؤدي إلى تلف النظام بالكامل وفقدان جميع البيانات.

**After (67 characters):**

> تحذير: لا توقف الجهاز أثناء التحديث. قد يتلف النظام وتفقد البيانات.

Difference: 55 characters (45.1% of before, measured).

## 12. Mixed Arabic and English, URL preserved

**Before (136 characters):**

> يمكنك الاطلاع على التوثيق الكامل للبرنامج من خلال زيارة الرابط التالي: https://example.com/docs حيث ستجد شرحا مفصلا لكل الخصائص المتاحة.

**After (40 characters):**

> التوثيق الكامل: https://example.com/docs

Difference: 96 characters (70.6% of before, measured).
