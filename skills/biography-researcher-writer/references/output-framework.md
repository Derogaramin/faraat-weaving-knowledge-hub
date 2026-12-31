# چارچوب موقت نتایج جستجو (Temporary Framework)

این فایل قالب دقیق فایل موقتی را که ایجنت جستجو پس از پایان مرحلهٔ جستجو
می‌سازد، تشریح می‌کند. این چارچوب، رابط میان جستجو و نگارش است.

## چرا چارچوب موقت

بدون چارچوب موقت، ایجنت نگارش مجبور است تمام نتایج جستجو را در context خود
نگه دارد، که این کار هم به مصرف token می‌انجامد و هم خطر از قلم افتادن
اطلاعات را بالا می‌برد. چارچوب موقت به‌عنوان یک «حافظهٔ ساختاریافته» عمل
می‌کند:

- ایجنت جستجو، اطلاعات را در آن می‌ریزد.
- ایجنت نگارش، بر اساس آن بیوگرافی را می‌نویسد.
- کاربر می‌تواند در صورت نیاز، خود چارچوب را بازبینی کند.

## مسیر فایل

چارچوب موقت در مسیر زیر ذخیره می‌شود:

```
/home/z/my-project/skills/biography-researcher-writer-workspace/<person-slug>/biography-tmp.md
```

که `<person-slug>` نام خانوادگی و نام کوچک با خط تیره است، مثلاً
`mirzakhani-maryam`.

## قالب چارچوب موقت

قالب کامل به‌صورت زیر است. این قالب با YAML frontmatter شروع می‌شود تا بخش‌های
ساختاریافته قابل پارس باشند، و سپس بخش‌های Markdown برای خوانایی انسانی.

```markdown
---
person:
  full_name_fa: "مریم میرزاخانی"
  full_name_en: "Maryam Mirzakhani"
  alternative_names:
    - "Maryam Mirzakhani Esfahani"
  birth_date: "1977-05-12"  # ISO 8601
  birth_place: "تهران، ایران"
  death_date: "2017-07-14"
  death_place: "استنفورد، کالیفرنیا، آمریکا"
  nationality: "ایرانی-آمریکایی"
  category: "scientific"  # political, scientific, artistic, business, religious, sports
  status: "deceased"  # living, deceased
  profession: "ریاضیدان"
  known_for: "جبر هندسی، Fields Medal"
search_meta:
  started_at: "2026-10-26T10:00:00Z"
  completed_at: "2026-10-26T10:15:00Z"
  queries_used:
    - "Maryam Mirzakhani site:stanford.edu"
    - "مریم میرزاخانی site:isna.ir"
    - "Maryam Mirzakhani Fields Medal"
  sources_count: 8
  categories_used:
    - governmental
    - encyclopedia
    - news
    - academic
---

# چارچوب موقت بیوگرافی: مریم میرزاخانی

## ۱. هویت شخصیت

- **نام کامل (فارسی)**: مریم میرزاخانی
- **نام کامل (انگلیسی)**: Maryam Mirzakhani
- **تاریخ تولد**: ۱۲ مهٔ ۱۹۷۷ (۲۲ اردیبهشت ۱۳۵۶)
- **محل تولد**: تهران، ایران
- **تاریخ فوت**: ۱۴ ژوئیهٔ ۲۰۱۷ (۲۳ تیر ۱۳۹۶)
- **محل فوت**: استنفورد، کالیفرنیا، آمریکا
- **ملیت**: ایرانی-آمریکایی
- **حرفه**: ریاضیدان، استاد دانشگاه استنفورد
- **دسته‌بندی**: علمی
- **وضعیت**: فوت‌شده

## ۲. raw_facts (تمام ادعاهای جمع‌آوری‌شده)

هر ادعا به‌صورت یک بلوک YAML ثبت می‌شود:

```yaml
- id: F001
  claim: "مریم میرزاخانی در ۱۲ مهٔ ۱۹۷۷ در تهران به دنیا آمد."
  source:
    name: "Wikipedia (en)"
    url: "https://en.wikipedia.org/wiki/Maryam_Mirzakhani"
    type: "encyclopedia"
    accessed: "2026-10-26"
  category: "identity"
  importance: 1
  verified: true

- id: F002
  claim: "وی در سال ۲۰۱۴ اولین زن و اولین ایرانی برندهٔ Fields Medal شد."
  source:
    name: "International Mathematical Union (IMU)"
    url: "https://www.mathunion.org/imu-awards/fields-medal/fields-medals-2014"
    type: "governmental"  # IMU نهاد رسمی است
    accessed: "2026-10-26"
  category: "achievement"
  importance: 1
  verified: true

- id: F003
  claim: "ایشان استاد دانشگاه استنفورد بود."
  source:
    name: "Stanford University Faculty Page"
    url: "https://mathematics.stanford.edu/person/maryam-mirzakhani"
    type: "personal_official"
    accessed: "2026-10-26"
  category: "career"
  importance: 1
  verified: true

# ... ادامهٔ ادعاها
```

## ۳. verified_facts (تأییدشده با ≥۲ منبع مستقل)

```yaml
verified:
  - fact_id: F001
    claim: "تاریخ تولد: ۱۲ مهٔ ۱۹۷۷ در تهران."
    confirming_sources:
      - source_id: F001  # Wikipedia
      - source_id: F004  # Britannica
      - source_id: F007  # Stanford
    category: "identity"
    confidence: "high"

  - fact_id: F002
    claim: "اولین زن برندهٔ Fields Medal در ۲۰۱۴."
    confirming_sources:
      - source_id: F002  # IMU
      - source_id: F005  # Reuters
      - source_id: F008  # Stanford News
    category: "achievement"
    confidence: "high"

  # ... ادامهٔ ادعاهای تأییدشده
```

## ۴. unverified_facts (تأییدنشده یا تک‌منبعی)

این ادعاها در متن نهایی با علامت `[نیازمند بررسی]` یا `[تک‌منبعی]` درج می‌شوند.

```yaml
unverified:
  - fact_id: F015
    claim: "ایشان در کودکی علاقهٔ زیادی به ادبیات داشت."
    source:
      name: "Interview with Quanta Magazine"
      url: "https://www.quantamagazine.org/..."
      type: "magazine"
      accessed: "2026-10-26"
    reason: "تک‌منبعی، مصاحبهٔ اولیه"
    recommended_action: "درج با علامت [تک‌منبعی]"
```

## ۵. conflicts (تعارض‌ها)

```yaml
conflicts:
  - topic: "تاریخ دقیق تولد"
    versions:
      - value: "۱۲ مهٔ ۱۹۷۷"
        sources: ["Wikipedia (en)", "Britannica", "Stanford"]
      - value: "۱۹۷۸"
        sources: ["BBC Persian (همان‌طور که در گذشته منتشر شده بود)"]
    resolution: "۱۲ مهٔ ۱۹۷۷ اولویت دارد (تأیید سه‌گانه از جمله منبع رسمی دانشگاه)."
    final_value: "۱۲ مهٔ ۱۹۷۷"
    note: "در متن نهایی، تاریخ ۱۹۷۷ ذکر می‌شود. منابع حاوی ۱۹۷۸ به‌دلیل قدیمی بودن، در پاورقی ذکر می‌شوند."
```

## ۶. timeline (رویدادهای تاریخ‌دار)

```yaml
timeline:
  - year: 1977
    month: 5
    day: 12
    event: "تولد در تهران"
    sources: ["F001", "F004", "F007"]

  - year: 1994
    event: "مدال طلا در المپیاد بین‌المللی ریاضی (هنگ کنگ)"
    sources: ["F009", "F010"]

  - year: 1995
    event: "مدال طلا در المپیاد بین‌المللی ریاضی (کانادا)، امتیاز کامل"
    sources: ["F009", "F011"]

  - year: 1999
    event: "کارشناسی ریاضی از دانشگاه صنعتی شریف"
    sources: ["F012", "F007"]

  - year: 2004
    event: "دکتری از دانشگاه هاروارد زیر نظر کورتس مک‌مولن"
    sources: ["F013", "F014"]

  - year: 2008
    event: "پیوستن به هیئت علمی دانشگاه استنفورد"
    sources: ["F007", "F008"]

  - year: 2014
    month: 8
    event: "دریافت Fields Medal در سئول"
    sources: ["F002", "F005", "F008"]

  - year: 2017
    month: 7
    day: 14
    event: "فوت در استنفورد بر اثر سرطان پستان"
    sources: ["F016", "F017", "F018"]
```

## ۷. sources (فهرست کامل منابع)

```yaml
sources:
  - id: S001
    name: "Stanford University Mathematics Faculty"
    url: "https://mathematics.stanford.edu/person/maryam-mirzakhani"
    type: "personal_official"
    publisher: "Stanford University"
    publish_date: "ongoing"
    accessed: "2026-10-26"
    language: "en"
    credibility: "high"
    used_for: ["identity", "career", "achievements"]

  - id: S002
    name: "Wikipedia (English) - Maryam Mirzakhani"
    url: "https://en.wikipedia.org/wiki/Maryam_Mirzakhani"
    type: "encyclopedia"
    publisher: "Wikipedia Foundation"
    publish_date: "Last modified 2026-09-15"
    accessed: "2026-10-26"
    language: "en"
    credibility: "medium-high"
    used_for: ["identity", "education", "achievements", "timeline"]
    notes: "منابع اولیهٔ ذکرشده در Wikipedia نیز استخراج شدند (S004، S005)."

  - id: S003
    name: "International Mathematical Union - Fields Medal 2014"
    url: "https://www.mathunion.org/imu-awards/fields-medal/fields-medals-2014"
    type: "governmental"  # نهاد بین‌المللی رسمی
    publisher: "IMU"
    publish_date: "2014"
    accessed: "2026-10-26"
    language: "en"
    credibility: "very high"
    used_for: ["achievements"]

  # ... ادامهٔ منابع
```

## ۸. verification_report (گزارش اعتبارسنجی)

```markdown
## گزارش اعتبارسنجی

- **کل ادعاها**: ۲۵
- **تأییدشده با ≥۲ منبع مستقل**: ۱۸
- **تأییدشده با ۱ منبع معتبر**: ۵
- **نیازمند بررسی**: ۲
- **تعارض‌ها**: ۱ (تاریخ تولد — حل‌شده با اولویت منبع رسمی)
- **منابع کلیدی**: ۸ منبع از ۴ دسته
  - دولتی/رسمی: ۱
  - دانشنامه‌ها: ۲
  - خبرگزاری‌ها: ۲
  - آکادمیک: ۱
  - وب‌سایت شخصی: ۱
  - تخصصی: ۱

### کیفیت منابع

- منابع با اعتبار بسیار بالا: ۳
- منابع با اعتبار بالا: ۳
- منابع با اعتبار متوسط: ۲

### پوشش موضوعی

- هویت: کامل (۴ منبع)
- تحصیلات: کامل (۳ منبع)
- مسیر حرفه‌ای: کامل (۴ منبع)
- دستاوردها: کامل (۳ منبع)
- زندگی شخصی: محدود (۲ منبع، ناقص)
- نقل‌قول‌ها: ۲ نقل‌قول از مصاحبه
```

## ۹. نکات برای ایجنت نگارش

این بخش، دستورالعمل‌های خاص برای ایجنت نگارش است:

```markdown
## نکات برای نگارش

1. بخش زندگی شخصی ناقص است؛ در متن نهایی صادقانه اعلام کن.
2. نقل‌قول‌ها از مصاحبه Quanta Magazine است؛ منبع اصلی را ذکر کن.
3. تعارض تاریخ تولد حل‌شده است؛ در پاورقی به منابع قدیمی اشارهٔ گذرا بکن.
4. تأکید ویژه بر Fields Medal و تأثیرات آن بر ریاضیات زنان.
5. در بخش میراث، به نقش ایشان به‌عنوان الگوی زنان در ریاضیات اشاره کن.
```

## قاعدهٔ کلی: کیفیت > کمیت

چارچوب موقت نباید پر از ادعاهای تکراری باشد. اگر ۳ منبع دقیقاً همان ادعا را
تکرار می‌کنند، یک ادعا با ۳ منبع ذکر می‌شود، نه ۳ ادعای جداگانه.

اگر فایل چارچوب موقت بیش از ۳۰۰ خط شد، احتمالاً اضافه‌کاری شده است. اطلاعات
تکراری را حذف کن.
