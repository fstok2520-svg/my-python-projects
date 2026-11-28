import random
import string
from urllib.parse import urlparse

# قاموس لتخزين الروابط: المفتاح هو الكود المختصر والقيمة هي الرابط الأصلي
urls = {}


def is_valid_url(url: str) -> bool:
    """التحقق من صحة الرابط المدخل وبنيته."""
    # تفكيك الرابط إلى أجزائه الأساسية (البروتوكول، اسم النطاق، المسار)
    parsed = urlparse(url)

    # التأكد أن البروتوكول هو http أو https فقط
    if parsed.scheme not in ("http", "https"):
        return False

    # التأكد من وجود اسم نطاق صالح ويحتوي على نقطة (مثل google.com)
    if not parsed.netloc or "." not in parsed.netloc:
        return False

    return True


def generate_short_code(length: int = 6) -> str:
    """توليد كود عشوائي فريد مكون من أحرف وأرقام."""
    # دمج الأحرف الكبيرة والصغيرة مع الأرقام
    characters = string.ascii_letters + string.digits

    while True:
        # اختيار 6 رموز عشوائية وتجميعها في نص واحد
        code = "".join(random.choices(characters, k=length))

        # التحقق أن الكود غير مستخدم مسبقاً لمنع التكرار (Collision Check)
        if code not in urls:
            return code


def shorten_url() -> None:
    """استقبال رابط طويل من المستخدم واختصاره وحفظه."""
    long_url = input("Enter the full URL (starting with http:// or https://): ").strip()

    # فحص صحة الرابط قبل قبوله
    if not is_valid_url(long_url):
        print("Invalid URL! Make sure it starts with http:// or https:// and has a valid domain.")
        return

    # التحقق إذا كان الرابط موجوداً مسبقاً لتجنب تكراره
    for existing_code, existing_url in urls.items():
        if existing_url == long_url:
            print(f"This URL is already shortened! Code: {existing_code}")
            return

    # توليد كود جديد وحفظه في القاموس
    short_code = generate_short_code()
    urls[short_code] = long_url
    print(f"URL shortened successfully! Short code: {short_code}")


def retrieve_url() -> None:
    """استرجاع الرابط الأصلي باستخدام الكود المختصر."""
    code = input("Enter the short code: ").strip()

    # البحث الآمن في القاموس باستخدام .get() لتجنب حدوث خطأ إذا لم يوجد الكود
    original_url = urls.get(code)

    if original_url:
        print(f"Original URL: {original_url}")
    else:
        print("Short code not found.")


def view_all_urls() -> None:
    """عرض جميع الروابط المحفوظة مع أكوادها المختصرة."""
    if not urls:
        print("No URLs saved yet.")
        return

    print("\n--- Saved URLs ---")
    for code, original_url in urls.items():
        print(f"{code}  ->  {original_url}")


def main() -> None:
    """الحلقة الرئيسية للقائمة التفاعلية."""
    while True:
        print("\n--- URL Shortener ---")
        print("1. Shorten a new URL")
        print("2. Retrieve original URL")
        print("3. View all saved URLs")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            shorten_url()
        elif choice == "2":
            retrieve_url()
        elif choice == "3":
            view_all_urls()
        elif choice == "4":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 4.")


# ضمان تشغيل البرنامج فقط عند فتح الملف مباشرة وليس عند استيراده
if __name__ == "__main__":
    main()
