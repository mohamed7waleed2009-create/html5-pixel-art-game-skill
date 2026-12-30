<div align="center">

# 🎮 مهارة صناعة ألعاب البيكسل آرت

[English](README.md) · **العربية** · [简体中文](README.zh-CN.md)

## [▶ العب النسخة التجريبية](https://mohamed7waleed2009-create.github.io/html5-pixel-art-game-skill/play/)

![معركة الزعيم](docs/images/boss.png)

</div>

<div dir="rtl">

**حوّل فكرة قصتك إلى لعبة أكشن بيكسل آرت في ملف HTML واحد.**

مهارة **Pixel Game Studio** ([SKILL.md](SKILL.md)) مخصصة لمساعدات الذكاء الاصطناعي اللي تقدر تشغّل كود. تسألك عن فكرتك، وتعطيك برومبتات جاهزة للصور (أو ترسم بالكود)، وتقص الصور، وتبني اللعبة، ويجربها لاعب آلي.

## لقطات من اللعبة

| الشاشة الرئيسية | خريطة المراحل |
|---|---|
| ![title](docs/images/title.png) | ![map](docs/images/map.png) |
| **مرحلة الغابة** | **مرحلة المقبرة** |
| ![forest](docs/images/level-forest.png) | ![graveyard](docs/images/level-graveyard.png) |
| **المتجر** | **النصر** |
| ![shop](docs/images/shop.png) | ![victory](docs/images/victory.png) |

## المميزات
- جري وقفز وهجوم وجرعة علاج، مع قفزة مزدوجة اختيارية
- موجات أعداء وزعيم بثلاث هجمات
- من مرحلة إلى ٥ مراحل، لكل منها خلفيتها وجوّها وقصتها
- متجر وعملات ونجوم وأفضل الأوقات وحفظ التقدم
- تحكم باللمس ولوحة المفاتيح
- قوائم بالإنجليزية أو العربية
- خيارات للصعوبة وقوة البطل والأسعار والموسيقى

## طريقة العمل
1. **الأسئلة:** القصة، والبطل، والأعداء، والزعيم، والمراحل، والاسم.
2. **الرسم:** صورك المولّدة، أو الرسم بالكود، أو خليط.
3. **الخطة:** توافق عليها قبل البناء.
4. **البناء والاختبار:** ملف `game.html` واحد يجربه لاعب آلي.
5. **التحسين:** تلعبها وتطلب التعديلات.

## التثبيت
**في Claude Code:**

</div>

```bash
git clone https://github.com/mohamed7waleed2009-create/html5-pixel-art-game-skill ~/.claude/skills/pixel-game-studio
```

<div dir="rtl">

**في تطبيق Claude:** من زر **Code** اختر **Download ZIP**، وفك الضغط، وسمِّ المجلد `pixel-game-studio`، ثم اضغطه كملف zip وأضفه في إعدادات المهارات (التوفر حسب خطتك ومؤسستك).

بعدها اكتب:

</div>

```text
Use the pixel-game-studio skill. I want to make my own game. Talk to me in Arabic.
```

<div dir="rtl">

## بناء المثال يدوياً

</div>

```bash
pip install -r requirements.txt
mkdir -p ../my-game/art
cp examples/game.json ../my-game/
python scripts/build.py ../my-game
```

<div dir="rtl">

## التحكم

| المفتاح | الوظيفة |
|---|---|
| الأسهم يمين ويسار | الحركة |
| السهم الأعلى | القفز |
| المسافة | الهجوم |
| H | جرعة العلاج |
| P أو Esc | إيقاف مؤقت |

## حدود المشروع
- نوع واحد من الألعاب: قتال جانبي.
- جُربت في متصفح Chromium آلياً، ولم تُجرب على جوالات حقيقية بعد.
- العدو `tank` والقوائم العربية في هذا المحرك لم تُجرب بعد.
- التقدم محفوظ في متصفح اللاعب، ولا توجد لوحة نتائج على الإنترنت.

## الترخيص
[Apache 2.0](LICENSE)

</div>
