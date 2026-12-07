# مكتبة pyeventsystem للغة APL

مكتبة pyeventsystem للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyeventsystem`.

## التثبيت

```
عمار مكتبة تحميل pyeventsystem
```

أو من داخل مشروعك:

```apl
استورد pyeventsystem
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyeventsystem`، فلازم تكون متسطبة:

```
pip install pyeventsystem
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 48، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيفينتسيستيم_ميدليوار_أساس_ميدليوار` | `pyeventsystem.middleware.BaseMiddleware` | دالة |
| `بيفينتسيستيم_ميدليوار_أساس_ميدليوار_أضف_هاندليرس` | `pyeventsystem.middleware.BaseMiddleware.add_handlers` | دالة |
| `بيفينتسيستيم_ميدليوار_أساس_ميدليوار_ديسكوفير_هاندليرس` | `pyeventsystem.middleware.BaseMiddleware.discover_handlers` | دالة |
| `بيفينتسيستيم_ميدليوار_أساس_ميدليوار_ونينستال` | `pyeventsystem.middleware.BaseMiddleware.uninstall` | دالة |
| `بيفينتسيستيم_ميدليوار_أساس_ميدليوار_ينستال` | `pyeventsystem.middleware.BaseMiddleware.install` | دالة |
| `بيفينتسيستيم_ميدليوار_اوتو_ديسكوفيريد_ميدليوار` | `pyeventsystem.middleware.AutoDiscoveredMiddleware` | دالة |
| `بيفينتسيستيم_ميدليوار_اوتو_ديسكوفيريد_ميدليوار_ينستال` | `pyeventsystem.middleware.AutoDiscoveredMiddleware.install` | دالة |
| `بيفينتسيستيم_ميدليوار_ديسباتش` | `pyeventsystem.middleware.dispatch` | دالة |
| `بيفينتسيستيم_ميدليوار_سيمبل_ميدليوار_ماناجير` | `pyeventsystem.middleware.SimpleMiddlewareManager` | دالة |
| `بيفينتسيستيم_ميدليوار_سيمبل_ميدليوار_ماناجير_أضف` | `pyeventsystem.middleware.SimpleMiddlewareManager.add` | دالة |
| `بيفينتسيستيم_ميدليوار_سيمبل_ميدليوار_ماناجير_احذف` | `pyeventsystem.middleware.SimpleMiddlewareManager.remove` | دالة |
| `بيفينتسيستيم_ميدليوار_وبسيرف` | `pyeventsystem.middleware.observe` | دالة |
| `بيفينتسيستيم_ميدليوار_يمبليمينت` | `pyeventsystem.middleware.implement` | دالة |
| `بيفينتسيستيم_ميدليوار_ينتيرسيبت` | `pyeventsystem.middleware.intercept` | دالة |
| `بيفينتسيستيم_يفينتس_أساس_يفينت_هاندلير` | `pyeventsystem.events.BaseEventHandler` | دالة |
| `بيفينتسيستيم_يفينتس_أساس_يفينت_هاندلير_ونسوبسكريب` | `pyeventsystem.events.BaseEventHandler.unsubscribe` | دالة |
| `بيفينتسيستيم_يفينتس_بلاك_هولدينج_يفينت_هاندلير` | `pyeventsystem.events.PlaceHoldingEventHandler` | دالة |
| `بيفينتسيستيم_يفينتس_سيمبل_يفينت_ديسباتشير` | `pyeventsystem.events.SimpleEventDispatcher` | دالة |
| `بيفينتسيستيم_يفينتس_سيمبل_يفينت_ديسباتشير_جلب_هاندليرس_فور_يفينت` | `pyeventsystem.events.SimpleEventDispatcher.get_handlers_for_event` | دالة |
| `بيفينتسيستيم_يفينتس_سيمبل_يفينت_ديسباتشير_ديسباتش` | `pyeventsystem.events.SimpleEventDispatcher.dispatch` | دالة |
| `بيفينتسيستيم_يفينتس_سيمبل_يفينت_ديسباتشير_سوبسكريب` | `pyeventsystem.events.SimpleEventDispatcher.subscribe` | دالة |
| `بيفينتسيستيم_يفينتس_سيمبل_يفينت_ديسباتشير_وبسيرف` | `pyeventsystem.events.SimpleEventDispatcher.observe` | دالة |
| `بيفينتسيستيم_يفينتس_سيمبل_يفينت_ديسباتشير_ونسوبسكريب` | `pyeventsystem.events.SimpleEventDispatcher.unsubscribe` | دالة |
| `بيفينتسيستيم_يفينتس_سيمبل_يفينت_ديسباتشير_يمبليمينت` | `pyeventsystem.events.SimpleEventDispatcher.implement` | دالة |
| `بيفينتسيستيم_يفينتس_سيمبل_يفينت_ديسباتشير_ينتيرسيبت` | `pyeventsystem.events.SimpleEventDispatcher.intercept` | دالة |
| `بيفينتسيستيم_يفينتس_وبسيرفينج_يفينت_هاندلير` | `pyeventsystem.events.ObservingEventHandler` | دالة |
| `بيفينتسيستيم_يفينتس_وبسيرفينج_يفينت_هاندلير_ينفوك` | `pyeventsystem.events.ObservingEventHandler.invoke` | دالة |
| `بيفينتسيستيم_يفينتس_يمبليمينتينج_يفينت_هاندلير` | `pyeventsystem.events.ImplementingEventHandler` | دالة |
| `بيفينتسيستيم_يفينتس_يمبليمينتينج_يفينت_هاندلير_ينفوك` | `pyeventsystem.events.ImplementingEventHandler.invoke` | دالة |
| `بيفينتسيستيم_يفينتس_ينتيرسيبتينج_يفينت_هاندلير` | `pyeventsystem.events.InterceptingEventHandler` | دالة |
| `بيفينتسيستيم_يفينتس_ينتيرسيبتينج_يفينت_هاندلير_ينفوك` | `pyeventsystem.events.InterceptingEventHandler.invoke` | دالة |
| `بيفينتسيستيم_ينتيرفاسيس_ميدليوار` | `pyeventsystem.interfaces.Middleware` | دالة |
| `بيفينتسيستيم_ينتيرفاسيس_ميدليوار_ماناجير` | `pyeventsystem.interfaces.MiddlewareManager` | دالة |
| `بيفينتسيستيم_ينتيرفاسيس_ميدليوار_ماناجير_أضف` | `pyeventsystem.interfaces.MiddlewareManager.add` | دالة |
| `بيفينتسيستيم_ينتيرفاسيس_ميدليوار_ماناجير_احذف` | `pyeventsystem.interfaces.MiddlewareManager.remove` | دالة |
| `بيفينتسيستيم_ينتيرفاسيس_ميدليوار_ونينستال` | `pyeventsystem.interfaces.Middleware.uninstall` | دالة |
| `بيفينتسيستيم_ينتيرفاسيس_ميدليوار_ينستال` | `pyeventsystem.interfaces.Middleware.install` | دالة |
| `بيفينتسيستيم_ينتيرفاسيس_هاندلير_استثناء` | `pyeventsystem.interfaces.HandlerException` | دالة |
| `بيفينتسيستيم_ينتيرفاسيس_يفينت_ديسباتشير` | `pyeventsystem.interfaces.EventDispatcher` | دالة |
| `بيفينتسيستيم_ينتيرفاسيس_يفينت_ديسباتشير_جلب_هاندليرس_فور_يفينت` | `pyeventsystem.interfaces.EventDispatcher.get_handlers_for_event` | دالة |
| `بيفينتسيستيم_ينتيرفاسيس_يفينت_ديسباتشير_ديسباتش` | `pyeventsystem.interfaces.EventDispatcher.dispatch` | دالة |
| `بيفينتسيستيم_ينتيرفاسيس_يفينت_ديسباتشير_سوبسكريب` | `pyeventsystem.interfaces.EventDispatcher.subscribe` | دالة |
| `بيفينتسيستيم_ينتيرفاسيس_يفينت_ديسباتشير_وبسيرف` | `pyeventsystem.interfaces.EventDispatcher.observe` | دالة |
| `بيفينتسيستيم_ينتيرفاسيس_يفينت_ديسباتشير_ونسوبسكريب` | `pyeventsystem.interfaces.EventDispatcher.unsubscribe` | دالة |
| `بيفينتسيستيم_ينتيرفاسيس_يفينت_ديسباتشير_ينتيرسيبت` | `pyeventsystem.interfaces.EventDispatcher.intercept` | دالة |
| `بيفينتسيستيم_ينتيرفاسيس_يفينت_هاندلير` | `pyeventsystem.interfaces.EventHandler` | دالة |
| `بيفينتسيستيم_ينتيرفاسيس_يفينت_هاندلير_ونسوبسكريب` | `pyeventsystem.interfaces.EventHandler.unsubscribe` | دالة |
| `بيفينتسيستيم_ينتيرفاسيس_يفينت_هاندلير_ينفوك` | `pyeventsystem.interfaces.EventHandler.invoke` | دالة |
