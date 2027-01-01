import requests
import time
import os

# تنظیمات
INPUT_FILE = "proxies.txt"        # فایل حاوی لیست پروکسی‌ها
OUTPUT_FILE = "working_proxies.txt" # فایل ذخیره پروکسی‌های سالم
TARGET_URL = "https://dl.google.com/dl/android/maven2/com/android/tools/build/gradle/9.0.1/gradle-9.0.1.pom"
TIMEOUT = 7 # حداکثر زمان انتظار برای هر پروکسی (ثانیه)

def test_and_save():
    # بررسی وجود فایل ورودی
    if not os.path.exists(INPUT_FILE):
        print(f"❌ خطا: فایل {INPUT_FILE} پیدا نشد! لطفا لیست پروکسی‌ها را در این فایل قرار دهید.")
        return

    # خواندن خطوط فایل
    with open(INPUT_FILE, "r") as f:
        lines = [line.strip() for line in f if line.strip()]

    print(f"🔍 تعداد {len(lines)} پروکسی برای تست بارگذاری شد...")
    
    # باز کردن فایل خروجی برای نوشتن نتایج (حالت append)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as out_file:
        count_success = 0
        
        for idx, proxy_raw in enumerate(lines, 1):
            # اصلاح فرمت آدرس پروکسی
            proxy_url = proxy_raw
            if not proxy_url.startswith(("http://", "https://", "socks5://", "socks4://")):
                proxy_url = "http://" + proxy_url # پیش‌فرض HTTP

            proxies = {"http": proxy_url, "https": proxy_url}
            
            print(f"[{idx}/{len(lines)}] در حال تست: {proxy_url} ...", end="\r")
            
            try:
                start_time = time.time()
                response = requests.get(TARGET_URL, proxies=proxies, timeout=TIMEOUT)
                elapsed = round((time.time() - start_time) * 1000)
                
                if response.status_code == 200:
                    out_file.write(proxy_raw + "\n")
                    out_file.flush() # ذخیره آنی در فایل
                    print(f"✅ [سالم] {proxy_url} | {elapsed}ms" + " " * 20)
                    count_success += 1
                else:
                    print(f"⚠️ [🙊خطا {response.status_code}] {proxy_url}" + " " * 20)
            
            except Exception:
                # برای جلوگیری از شلوغی کنسول در صورت خطا چیزی چاپ نمی‌کنیم
                pass

    print("\n" + "="*40)
    print(f"✅ عملیات پایان یافت.")
    print(f"📂 تعداد {count_success} پروکسی سالم در فایل '{OUTPUT_FILE}' ذخیره شد.")
    print("="*40)

if __name__ == "__main__":
    test_and_save()
