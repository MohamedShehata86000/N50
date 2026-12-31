import json
import random
import string
import time
import uuid
import requests
import telebot
print("workinnnnnnng")
#### bot spam ###
tok = "8128789997:AAGWggxuFWlQR5zTE97DAMrpavfWHo8nQ3w"
ch_id = "7037898496"
botA = telebot.TeleBot(token=tok)
s = requests.Session()


def generate_code(prefix, length):
    random_part = ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))
    return prefix + random_part


prefix = "VFEDEC50F-"

#T="A17"
def Test():
    random_uuid_str = str(uuid.uuid4())
    z = generate_code(prefix, 8)
    print(z)
    #z=T

    headers = {
        'Accept': "application/json, text/plain, */*",
        'User-Agent': "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Mobile Safari/537.36",
        'x-visitor-id': random_uuid_str,
        'sec-ch-ua-mobile': "?1",
        'baggage': "sentry-environment=cloudrun,sentry-release=com%404.1.48,sentry-public_key=ec9c0503cdafdeb06ce4df02e9fa4d1a,sentry-trace_id=c6de96d1b2ca46d2b141e1d92af8fb15,sentry-sample_rate=0.1,sentry-sampled=false",
        'sentry-trace': "c6de96d1b2ca46d2b141e1d92af8fb15-a08d2a8ed052022e-0",
        'x-ab-test': "",
        'x-lng': "312205224",
        'x-content': "mobile",
        'x-locale': "ar-eg",
        'x-platform': "web",
        'x-cms': "v2",
        'x-ecom-zonecode': "EG-CAI-S10",
        'cache-control': "no-cache, max-age=0, must-revalidate, no-store",
        'x-mp-country': "eg",
        'x-lat': "300631437",
        'sec-gpc': "1",
        'origin': "https://www.noon.com",
        'sec-fetch-site': "same-origin",
        'sec-fetch-mode': "cors",
        'sec-fetch-dest': "empty",
        'referer': "https://www.noon.com/egypt-ar/baby-daily-moisturizer-150-ml/ZC4B48C6745BE38BF727AZ/p/?o=zc4b48c6745be38bf727az-1",
        'accept-language': "ar-EG,ar;q=0.9",
        'priority': "u=1, i",
    }

    s.post(
        'https://www.noon.com/_vs/nc/mp-noon-api-cart/cart/item/zc4b48c6745be38bf727az-1/1',
        headers=headers,
        json={},
    )

    cookies1 = {
        'visitor_id': random_uuid_str,
        'nloc': 'ar-eg',
        'visitorId': 'dc27fc65-09d5-4f03-81ee-736c945325a9',
    }

    headers1 = {
        'x-visitor-id': random_uuid_str,
        'User-Agent': "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Mobile Safari/537.36",
        'Accept': "application/json, text/plain, */*",
        'Content-Type': "application/json",
        'sec-ch-ua-platform': "\"Android\"",
        'sec-ch-ua': "\"Brave\";v=\"159\", \"Not/A)Brand\";v=\"8\", \"Chromium\";v=\"159\"",
        'sec-ch-ua-mobile': "?1",
        'baggage': "sentry-environment=cloudrun,sentry-release=com%404.1.48,sentry-public_key=ec9c0503cdafdeb06ce4df02e9fa4d1a,sentry-trace_id=7dac3031d47d47be80d630d69f87b2ff,sentry-sample_rate=0.1,sentry-sampled=true",
        'sentry-trace': "7dac3031d47d47be80d630d69f87b2ff-954eeab8ad213df0-1",
        'x-ab-test': "",
        'x-lng': "312205224",
        'x-content': "mobile",
        'x-locale': "ar-eg",
        'x-platform': "web",
        'x-cms': "v2",
        'x-ecom-zonecode': "EG-CAI-S10",
        'cache-control': "no-cache, max-age=0, must-revalidate, no-store",
        'x-mp-country': "eg",
        'x-lat': "300631437",
        'sec-gpc': "1",
        'origin': "https://www.noon.com",
        'sec-fetch-site': "same-origin",
        'sec-fetch-mode': "cors",
        'sec-fetch-dest': "empty",
        'referer': "https://www.noon.com/egypt-ar/cart/",
        'accept-language': "ar-EG,ar;q=0.9",
        'priority': "u=1, i",
    }

    url2 = f'https://www.noon.com/_vs/nc/mp-noon-api-cart/coupon?code={z}&showCart'
    print(url2)

    response1_text = s.post(
        url2,
        cookies=cookies1,
        headers=headers1,
        json={},
    ).text

    print(response1_text)

    # محاولة قراءة الرد كـ JSON أولاً (الأدق)
    is_valid = False
    coupon_msg = ""
    try:
        data = json.loads(response1_text)
        coupon = data.get("coupon") or {}
        state = coupon.get("state")
        error = coupon.get("error")
        coupon_msg = coupon.get("message") or ""

        if state == "success" and not error:
            is_valid = True
    except json.JSONDecodeError:
        pass

    # فحص نصي احتياطي بالعربي والإنجليزي
    if (
        is_valid
        or "مبروك عليك الخصم" in response1_text
        or "Hurray! You got a discount!" in response1_text
        or "Coupon valid on selected items only" in response1_text
        or "Coupon is only valid" in response1_text
    ):
        print("مبروك عليك الخصم!")
        msg = f"كوبون شغال: {z}"
        if coupon_msg:
            msg += f"\n{coupon_msg}"
        botA.send_message(chat_id=ch_id, text=msg)
    elif "Oops! Coupon code invalid" in response1_text or "غير صالح" in response1_text:
        print("الكوبون غير صالح")


while True:
    try:
        Test()
    except Exception as e:
        print("Error:", e)
        time.sleep(1)
