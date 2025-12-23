from django.utils.timezone import localtime
from django.utils.dateparse import parse_datetime
import jdatetime

def to_jalali(datetime_obj):
    """
    دریافت datetime یا str و تبدیل به تاریخ شمسی
    """
    if not datetime_obj:
        return ""

    # اگر ورودی رشته بود، به datetime تبدیل کنیم
    if isinstance(datetime_obj, str):
        datetime_obj = parse_datetime(datetime_obj)

    # اگر باز هم None بود (یعنی نتونست تبدیل کنه)
    if datetime_obj is None:
        return ""

    # تبدیل به زمان محلی
    local_dt = localtime(datetime_obj)

    # تبدیل به تاریخ جلالی
    jalali_date = jdatetime.datetime.fromgregorian(datetime=local_dt)
    return jalali_date.strftime("%Y/%m/%d _ %H:%M")
