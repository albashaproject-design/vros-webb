# VROS-WEBB

[العربية](#بالعربية)

A skill for Claude Code that builds a complete website step by step: from the first idea to a secure, tested, live site.

It interviews you before it writes any code, and it does not move to the next phase until the current one has proof.

## What it does

| Phase | Result |
|---|---|
| 1. Discovery | up to eight short rounds of questions: goal, pages, look, roles, dashboard, payments, tools, hosting and budget |
| 2. Architecture | structure and tools, each with its reason and cost |
| 3. Database | safe tables, migrations and history |
| 4. Back end | permissions checked on the server, with tests |
| 5. Design | a look that belongs to your business, with 18 checks against the "AI-made" look |
| 6. Dashboard | only if you want one, built around each person's daily work |
| 7. Security and infrastructure | encryption, secrets, backups that were really restored, alerts |
| 8. Testing | 13 areas, each item marked pass, fail, not checked or does not apply |
| 9. Launch | your yes, publish, check the live site, and a way back |
| 10. Learning | every mistake becomes a rule or a test |

It is self-contained: it does not call other skills. It works with right-to-left languages and answers in yours.

## Install

You need [Claude Code](https://claude.com/claude-code). On this page choose **Code**, then **Download ZIP**, and extract it. Rename the folder to `vros-webb` and copy it to:

- `~/.claude/skills/vros-webb` for all your projects, or
- `.claude/skills/vros-webb` inside one project.

Then start a new session and type:

```
/vros-webb I want a website for my bicycle repair shop
```

## Permissions

On first use it asks whether you give full permission or want to be asked at each step. Either way it always asks before it deletes data, spends money, launches publicly or changes a database that holds real data. Your own Claude Code settings always win.

## Check scripts

The four scripts in `scripts/` test a running site. They need Python 3.11 or later.

- `probe.py` and `load.py` need nothing else.
- `sweep.py` and `design.py` need [Playwright](https://playwright.dev/python/) (`pip install playwright`) and Microsoft Edge, or another browser chosen with `--browser`.
- The accessibility rules in `sweep.py` need the [axe-core](https://github.com/dequelabs/axe-core) file, given with `--axe`.

Playwright (Apache-2.0) and axe-core (MPL-2.0) are separate projects and are not included here.

Test only sites that you own or have permission to test. `load.py` refuses a site that is not on your computer unless you pass `--owner-approved`.

## What to expect

- It was tried by building one small booking site with a dashboard, on Windows. A public launch, a real phone and other systems have not been tried yet.
- It lowers risk; it does not guarantee a site without faults or a "fully secure" one. For payments, health data or legal duties, have a specialist review the result.

## Contribute

Open an issue with what happened, the real cause, and the rule or test that would have prevented it. Remove names, addresses and secrets first.

## License

[MIT](LICENSE) © 2026 IMVYA

---

<div dir="rtl">

## بالعربية

مهارة لـ Claude Code تبني موقعًا كاملًا خطوة بخطوة: من الفكرة الأولى إلى موقع منشور وآمن ومُختبَر.

تسألك قبل أن تكتب أي كود، ولا تنتقل إلى مرحلة قبل إثبات نجاح التي قبلها.

### ماذا تفعل

| المرحلة | النتيجة |
|---|---|
| 1. الفهم | حتى ثماني جولات قصيرة من الأسئلة: الهدف والصفحات والشكل والأدوار ولوحة التحكم والدفع والأدوات والاستضافة والميزانية |
| 2. الهيكلة | بنية المشروع وأدواته، ولكل اختيار سببه وتكلفته |
| 3. قاعدة البيانات | جداول آمنة وتغييرات مدروسة وسجل لما تغيّر |
| 4. الباك إند | صلاحيات تُفحص في الخادم، ومعها اختبارات |
| 5. التصميم | شكل يخص نشاطك، مع 18 فحصًا حتى لا يبدو من صنع الذكاء الاصطناعي |
| 6. لوحة التحكم | إن أردتها فقط، وتُبنى حول العمل اليومي لكل شخص |
| 7. الأمن والبنية التحتية | تشفير، وحماية الأسرار، ونسخ احتياطية جُرّب استرجاعها فعلًا، وتنبيهات |
| 8. الاختبار | 13 مجالًا، وكل بند نتيجته: سليم أو عيب أو لم يُفحص أو لا ينطبق |
| 9. النشر | موافقتك، ثم النشر، ثم فحص الموقع الحي، مع طريق للرجوع |
| 10. التعلم | كل خطأ يصبح قاعدة أو اختبارًا |

المهارة مستقلة ولا تستدعي مهارات أخرى. تدعم اللغات التي تُكتب من اليمين، وترد عليك بلغتك.

### التثبيت

تحتاج إلى [Claude Code](https://claude.com/claude-code). من هذه الصفحة اختر **Code** ثم **Download ZIP** وفك الضغط. سمِّ المجلد `vros-webb` وانسخه إلى أحد المكانين:

- لكل مشاريعك: `~/.claude/skills/vros-webb`
- لمشروع واحد: `.claude/skills/vros-webb` داخل المشروع

ثم ابدأ جلسة جديدة واكتب:

```
/vros-webb أريد موقعًا لورشة تصليح دراجات
```

### الأذونات

تسألك أول مرة: هل تعطيها إذنًا كاملًا أم تسألك عند كل خطوة؟ وفي الحالتين تسأل دائمًا قبل حذف البيانات، أو إنفاق المال، أو النشر للعامة، أو تغيير قاعدة فيها بيانات حقيقية. وإعداداتك في Claude Code هي المقدَّمة دائمًا.

### أدوات الفحص

في مجلد `scripts` أربع أدوات تفحص موقعًا يعمل، وتحتاج إلى Python 3.11 أو أحدث.

- الأداتان `probe.py` و`load.py` لا تحتاجان شيئًا آخر.
- الأداتان `sweep.py` و`design.py` تحتاجان [Playwright](https://playwright.dev/python/) ومتصفح Microsoft Edge، أو متصفحًا آخر تختاره بالخيار `--browser`.
- فحص إمكانية الوصول في `sweep.py` يحتاج ملف [axe-core](https://github.com/dequelabs/axe-core) بالخيار `--axe`.

هاتان أداتان مستقلتان (Apache-2.0 وMPL-2.0) وغير مرفقتين هنا.

افحص فقط المواقع التي تملكها أو لديك إذن بفحصها.

### ماذا تتوقع

- جُرّبت ببناء موقع حجز صغير واحد مع لوحة تحكم، على Windows. لم يُجرَّب بها نشر عام ولا هاتف حقيقي ولا أنظمة أخرى بعد.
- تقلل المخاطر، ولا تضمن موقعًا بلا أخطاء أو «آمنًا تمامًا». إن كان في موقعك دفع أو بيانات صحية أو التزامات قانونية، فاطلب مراجعة مختص.

### المساهمة

افتح Issue واكتب ما حدث، وسببه الحقيقي، والقاعدة أو الاختبار الذي كان سيمنعه. احذف الأسماء والعناوين والأسرار أولًا.

### الترخيص

[MIT](LICENSE) © 2026 IMVYA

</div>
