School Registration - Final Update (Django 5.2)

این بسته برای تکمیل همان پروژه فعلی توست. لازم نیست پروژه جدید بسازی.

مهم: این بسته اطلاعات موجود، حساب‌های کاربران و دیتابیس را حذف نمی‌کند.
فایل‌های موجودی که تغییر می‌کنند، قبل از نصب در پوشه backup ذخیره خواهند شد.
models.py / db.sqlite3 / migrations / config/settings.py تغییر نمی‌کنند.

نصب روی ویندوز:
۱. ZIP را دانلود کن و از حالت فشرده خارج کن.
۲. پوشه school_final_update را به داخل پوشه زیر کپی کن:
   C:\Users\alireza\Desktop\school_registration
۳. در ترمینال VS Code این‌ها را اجرا کن:
   cd C:\Users\alireza\Desktop\school_registration
   .\.venv\Scripts\Activate.ps1
   python .\school_final_update\apply_update.py
   python manage.py check
   python manage.py runserver

آدرس‌ها:
- Home                  http://127.0.0.1:8000/
- About                 http://127.0.0.1:8000/about/
- Admission Guide       http://127.0.0.1:8000/admission-guide/
- Parent Sign Up        http://127.0.0.1:8000/accounts/signup/
- Login                 http://127.0.0.1:8000/accounts/login/
- Parent Dashboard      http://127.0.0.1:8000/accounts/dashboard/
- Student Registration  http://127.0.0.1:8000/admissions/register/
- Staff Admin           http://127.0.0.1:8000/admin/

اطمینان حاصل کن که در ادمین Academic Year 2026-2027 فعال است و Grade Levelها وجود دارند.
برای تست حساب والد معمولی بساز (نه حساب superuser).

نکته: کنترل ظرفیت کنونی در متد clean مدل Application باقی می‌ماند؛ این اعتبارسنجی برای
فرم Django Admin آزمایش شده اما در شرایط هم‌زمان/استفاده واقعی تضمین قطعی نیست.
سایت فعلاً نسخه قابل ارائه محلی دانشگاهی است، نه یک سامانه آماده استقرار عمومی با داده واقعی.

اگر صفحه CSS بدون ظاهر بود، مطمئن شو STATICFILES_DIRS داخل config/settings.py به
BASE_DIR / 'static' اشاره می‌کند؛ برای Bootstrap اتصال اینترنت لازم است.

اگر Modelها و migrations قبلاً درست اجرا شده‌اند، با این آپدیت نیازی به migrate جدید نیست.
