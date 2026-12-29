Last updated: 2026-12-04

# مكتبة fluent_logger للغة APL

مكتبة fluent للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fluent`.

## التثبيت

```
عمار مكتبة تحميل fluent_logger
```

أو من داخل مشروعك:

```apl
استورد fluent
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fluent`، فلازم تكون متسطبة:

```
pip install fluent-logger
```

## الكلمات اللي بتضيفها

**28 عنصراً عربياً** (الدوال: 26، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فلوينت_اسينتشاندلير_فلوينت_هاندلير` | `fluent.asynchandler.FluentHandler` | دالة |
| `فلوينت_اسينتشاندلير_فلوينت_هاندلير_جلب_سيندير_كلاس` | `fluent.asynchandler.FluentHandler.getSenderClass` | دالة |
| `فلوينت_اسينكسيندير_أغلق` | `fluent.asyncsender.close` | دالة |
| `فلوينت_اسينكسيندير_جلب_جلوبال_سيندير` | `fluent.asyncsender.get_global_sender` | دالة |
| `فلوينت_اسينكسيندير_سيتوب` | `fluent.asyncsender.setup` | دالة |
| `فلوينت_اسينكسيندير_فلوينت_سيندير` | `fluent.asyncsender.FluentSender` | دالة |
| `فلوينت_اسينكسيندير_فلوينت_سيندير_أغلق` | `fluent.asyncsender.FluentSender.close` | دالة |
| `فلوينت_سيندير_أغلق` | `fluent.sender.close` | دالة |
| `فلوينت_سيندير_جلب_جلوبال_سيندير` | `fluent.sender.get_global_sender` | دالة |
| `فلوينت_سيندير_سيتوب` | `fluent.sender.setup` | دالة |
| `فلوينت_سيندير_فلوينت_سيندير` | `fluent.sender.FluentSender` | دالة |
| `فلوينت_سيندير_فلوينت_سيندير_أغلق` | `fluent.sender.FluentSender.close` | دالة |
| `فلوينت_سيندير_فلوينت_سيندير_امسح_آخر_خطأ` | `fluent.sender.FluentSender.clear_last_error` | دالة |
| `فلوينت_سيندير_فلوينت_سيندير_يميت` | `fluent.sender.FluentSender.emit` | دالة |
| `فلوينت_سيندير_فلوينت_سيندير_يميت_ويث_وقت` | `fluent.sender.FluentSender.emit_with_time` | دالة |
| `فلوينت_سيندير_يفينت_وقت` | `fluent.sender.EventTime` | دالة |
| `فلوينت_سيندير_يفينت_وقت_فروم_ونيكس_نانو` | `fluent.sender.EventTime.from_unix_nano` | دالة |
| `فلوينت_هاندلير_فلوينت_ريكورد_فورماتير` | `fluent.handler.FluentRecordFormatter` | دالة |
| `فلوينت_هاندلير_فلوينت_ريكورد_فورماتير_فورمات` | `fluent.handler.FluentRecordFormatter.format` | دالة |
| `فلوينت_هاندلير_فلوينت_ريكورد_فورماتير_وسيس_وقت` | `fluent.handler.FluentRecordFormatter.usesTime` | دالة |
| `فلوينت_هاندلير_فلوينت_هاندلير` | `fluent.handler.FluentHandler` | دالة |
| `فلوينت_هاندلير_فلوينت_هاندلير_أغلق` | `fluent.handler.FluentHandler.close` | دالة |
| `فلوينت_هاندلير_فلوينت_هاندلير_جلب_سيندير_كلاس` | `fluent.handler.FluentHandler.getSenderClass` | دالة |
| `فلوينت_هاندلير_فلوينت_هاندلير_جلب_سيندير_ينستانك` | `fluent.handler.FluentHandler.getSenderInstance` | دالة |
| `فلوينت_هاندلير_فلوينت_هاندلير_يميت` | `fluent.handler.FluentHandler.emit` | دالة |
| `فلوينت_يفينت_يفينت` | `fluent.event.Event` | دالة |
| `فلوينت_اسينكسيندير_افتراضي_QUEUE_أقصى_حجم` | `fluent.asyncsender.DEFAULT_QUEUE_MAXSIZE` | ثابت |
| `فلوينت_اسينكسيندير_افتراضي_QUEUE_سيركولار` | `fluent.asyncsender.DEFAULT_QUEUE_CIRCULAR` | ثابت |
