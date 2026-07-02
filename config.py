import os

# ─────────────────────────────────────────────
# عنوان الـ Laravel backend
# غيّره ليبقى مطابق لعنوان سيرفر Laravel الحالي بتاعك
# (محلي وقت التطوير، أو دومين حقيقي وقت النشر)
# ─────────────────────────────────────────────
LARAVEL_BASE_URL = os.getenv("LARAVEL_BASE_URL", "http://127.0.0.1:8000")

# الـ endpoint اللي بيتحقق من صلاحية الـ Bearer Token
# (المفروض يطابق GET /api/me في الـ Laravel بتاعك،
#  وهو اللي بيرجع بيانات المستخدم بما فيها role)
LARAVEL_VALIDATE_URL = f"{LARAVEL_BASE_URL}/api/me"

# الـ endpoint اللي بيستقبل الحضور النهائي بعد كل سيشن
LARAVEL_ATTENDANCE_STORE_URL = f"{LARAVEL_BASE_URL}/api/attendance/store"

# ─────────────────────────────────────────────
# مفتاح الـ API الثابت بين الموديل والـ Laravel
# ده اللي شايفه مكتوب صريح (hardcoded) في routers/sync_session.py
# الأفضل تنقله لـ environment variable بدل ما يفضل ثابت في الكود
# ─────────────────────────────────────────────
INTERNAL_API_KEY = os.getenv("INTERNAL_API_KEY", "NgnsLEnJo64GQyF6yz225n9X8s1v2")
