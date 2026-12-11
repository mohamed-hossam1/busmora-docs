# Jina Reader (`r.jina.ai`) Extraction Benchmark
- **Usable:** 9/10 | **Arabic PDFs:** 2/2
- **P50 API Latency (usable):** 10300 ms | **Avg:** 14123 ms
- **Total Output Tokens Billed:** 64796

| Type | Market | URL | HTTP | Latency (ms) | Chars | Clean Chars | Tokens | Usable | Title / Issue |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| gov_portal | EG | `https://www.cbe.org.eg/ar` | 200 | 7080 | 41160 | 40902 | 18157 | True | الصفحة الرئيسية |
| gov_pdf | EG | `https://fra.gov.eg/wp-content/uploads/2023/05/%d9%82%d8%b1%d8%a7%d8%b1-94-2023-%d8%a8%d8%aa%d8%b9%d8%af%d9%8a%d9%84-%d9%82%d8%b1%d8%a7%d8%b1-56-2020.pdf` | 200 | 8428 | 2513 | 2481 | 4357 | True | %D9%82%D8%B1%D8%A7%D8%B1-94-2023-%D8%A8%D8%AA%D8%B9%D8%AF%D9%8A%D9%84-%D9%82%D8%B1%D8%A7%D8%B1-56-2020.pdf |
| gov_pdf | SA | `https://www.sama.gov.sa/ar-sa/Supervision/SandBox/Documents/Regulatory_Sandbox_Framework-AR.pdf` | 200 | 42744 | 24631 | 24329 | 17632 | True | Sandbox |
| gov_portal | SA | `https://zatca.gov.sa/ar` | 200 | 10438 | 7505 | 7391 | 3955 | True | هيئة الزكاة والضريبة والجمارك |
| gov_waf | SA | `https://www.monshaat.gov.sa/ar` | 422 | 39500 | 0 | 0 | 0 | False | {"data":null,"cause":{"log":["  - navigating to \"https://www.monshaat.gov.sa/ar\", waiting until \"networkidle\""],"name":"TimeoutError"},"code":422,"name":"AssertionFailureError","status":42206,"message":"Failed to goto https://www.monshaat.gov.sa: TimeoutError: page.goto: Timeout 30000ms exceeded |
| news | EG | `https://www.ahram.org.eg` | 200 | 20061 | 275 | 272 | 67 | True | This page contains iframe that are currently hidden, consider enabling iframe processing.
This page maybe requiring CAPTCHA, please make sure you are authorized to access this page. |
| news | SA | `https://sabq.org` | 200 | 8676 | 11647 | 11618 | 7691 | True | سبق الذكية - صحيفة سبق الإلكترونية |
| saas_pricing | SA | `https://www.foodics.com/foodics-pricing-ksa/` | 200 | 8361 | 17935 | 17859 | 5991 | True | Foodics Pricing KSA |
| saas_pricing | SA | `https://salla.com/pricing/` | 200 | 10300 | 254 | 251 | 55 | True | This page contains iframe that are currently hidden, consider enabling iframe processing.
This page maybe requiring CAPTCHA, please make sure you are authorized to access this page. |
| corporate | EG | `https://paymob.com/en` | 200 | 11023 | 25231 | 24988 | 6891 | True | Transforming Digital Payments / Paymob / MENAP |

## https://www.cbe.org.eg/ar (gov_portal, EG)
- **Usable:** True | **HTTP:** 200 | **Latency:** 7080 ms | **Tokens:** 18157 | **Warning:** None | **Error:** None
```
[](https://www.cbe.org.eg/ar)

Banner Search ![Image 9: close](https://www.cbe.org.eg/assets/cbe/img/icons/navigation/close.svg)

*   [التوظيف](https://www.cbe.org.eg/ar/careers)
*   [اتصل بنا](https://www.cbe.org.eg/ar/contact-us)
*   [علاقات المستثمرين](https://www.cbe.org.eg/ar/investor-relations)
*   [حماية حقوق العملاء](https://www.cbe.org.eg/ar/consumer-protection)

[English](https://www.cbe.org.eg/en/)

[English](https://www.cbe.org.eg/en/
```

## https://fra.gov.eg/wp-content/uploads/2023/05/%d9%82%d8%b1%d8%a7%d8%b1-94-2023-%d8%a8%d8%aa%d8%b9%d8%af%d9%8a%d9%84-%d9%82%d8%b1%d8%a7%d8%b1-56-2020.pdf (gov_pdf, EG)
- **Usable:** True | **HTTP:** 200 | **Latency:** 8428 ms | **Tokens:** 4357 | **Warning:** None | **Error:** None
```
اﻟﻮﻗﺎﺋﻊ اﻟﻤﺼﺮﯾﺔ –اﻟﻌﺪد ٩١ ﺗﺎﺑﻊ )أ(ﻓﻰ١٩ أﺑﺮﯾﻞ ﺳﻨﺔ ٢٠٢٣ ١٩ 

# ﺍهلﻴﺌﺔ ﺍﻟﻌﺎﻣﺔ ﻟﻠﺮﻗﺎﺑﺔ ﺍملﺎﻟﻴﺔ 

ﻗﺮﺍﺭ جمﻠﺲ ﺇﺩﺍﺭﺓ ﺍهلﻴﺌﺔ ﺭﻗﻢ ٩٤ ﻟﺴﻨﺔ ٢٠٢٣ 

ﺒﺘﺎﺭﻴﺦ ١٢ /٤/٢٠٢٣ ﺒﺘﻌﺩﻴل ﻗﺭﺍﺭ ﻤﺠﻠﺱ ﺇﺩﺍﺭﺓ ﺍﻟﻬﻴﺌﺔ ﺭﻗﻡ ٥٦ ﻟﺴﻨﺔ ٢٠٢٠ ﺒﺸﺄﻥ ﺸﺭﻭﻁ ﻭﻀﻭﺍﺒﻁ ﺍﻟﺘﺄﺴﻴﺱ ﻭﺍﻟﺘﺭﺨﻴﺹ ﺒﻤﺯﺍﻭﻟﺔ ﻨﺸﺎﻁ ﺍﻟﺘﻤﻭﻴل ﺍﻻﺴﺘﻬﻼﻜ ﻰﻭﺸﺭﻭﻁ ﻭﻀﻭﺍﺒﻁ ﺍﻟﺘﺭﺨﻴﺹ ﻟﻤﻘﺩﻤ ﻰﺍﻟﺘﻤﻭﻴل ﺍﻻﺴﺘﻬﻼﻜﻲ 

جمﻠﺲ ﺇﺩﺍﺭﺓ ﺍهلﻴﺌﺔ ﺍﻟﻌﺎﻣﺔ ﻟﻠﺮﻗﺎﺑﺔ ﺍملﺎﻟﻴﺔ 

ﺒﻌﺩ ﺍﻻﻁﻼﻉ ﻋﻠﻰ ﺍﻟﻘﺎﻨﻭﻥ ﺭﻗﻡ ١٠ ﻟﺴﻨﺔ ٢٠٠٩ ﺒﺘﻨﻅﻴﻡ ﺍﻟﺭﻗﺎﺒـﺔ ﻋﻠـﻰ ﺍﻷﺴـﻭﺍﻕ ﻭﺍﻷﺩﻭﺍﺕ ﺍﻟﻤﺎﻟﻴﺔ ﻏﻴﺭ ﺍﻟﻤﺼﺭﻓﻴﺔ
```

## https://www.sama.gov.sa/ar-sa/Supervision/SandBox/Documents/Regulatory_Sandbox_Framework-AR.pdf (gov_pdf, SA)
- **Usable:** True | **HTTP:** 200 | **Latency:** 42744 ms | **Tokens:** 17632 | **Warning:** None | **Error:** None
```
اإلطارالتنظيمي للبيئة التجريبية التشريعية 

# البنك املركزي السعودي    

> (إصدار 2018 م)
> تم التحديث أغسطس، 2022 م2 | ص ف ح ة

# جدول املحتويات 

## 3 مقدمة 

## 3 أهداف البيئة التجريبية التشريعية 

## 4 نطاق البيئة التجريبية التشريعية 

## 5 فئات املتقدمين 

## 6 معايير األهلية 

## 8 أنواع اإلعفاءات 

## 9 مراحل البيئة التجريبية التشريعية 

## 10  املرحلة األولى :تقديم طلب االنضمام 

## 11  املرحلة الثانية :تقييم الجاهزية التشغيلية 

```

## https://zatca.gov.sa/ar (gov_portal, SA)
- **Usable:** True | **HTTP:** 200 | **Latency:** 10438 ms | **Tokens:** 3955 | **Warning:** None | **Error:** None
```
![Image 1: icon](https://zatca.gov.sa/ar/Pages/default.aspx#)

يمكنك الآن إجراء جميع خدماتك المتعلقة بالزكاة عبر الإنترنت بما في ذلك الحساب.

[عرض الكل](https://zatca.gov.sa/ar/Pages/default.aspx)

## زاتكا في أرقام

أرقـــامنـــا تــعــكــس الـتـــزامنـــا بــتــحقـيق رؤيتــنــا الاســتراتيــجية في أن نكون نموذجًا عالميًا في حماية الوطن وإدارة الزكاة والضرائب والجمارك وتيسير التجارة بفعالية مع التركيز على العميل

![Image 2: +194](https://zatca.g
```

## https://www.monshaat.gov.sa/ar (gov_waf, SA)
- **Usable:** False | **HTTP:** 422 | **Latency:** 39500 ms | **Tokens:** None | **Warning:** None | **Error:** {"data":null,"cause":{"log":["  - navigating to \"https://www.monshaat.gov.sa/ar\", waiting until \"networkidle\""],"name":"TimeoutError"},"code":422,"name":"AssertionFailureError","status":42206,"message":"Failed to goto https://www.monshaat.gov.sa: TimeoutError: page.goto: Timeout 30000ms exceeded
```

```

## https://www.ahram.org.eg (news, EG)
- **Usable:** True | **HTTP:** 200 | **Latency:** 20061 ms | **Tokens:** 67 | **Warning:** This page contains iframe that are currently hidden, consider enabling iframe processing.
This page maybe requiring CAPTCHA, please make sure you are authorized to access this page. | **Error:** None
```
![Image 1: Icon for www.ahram.org.eg](https://www.ahram.org.eg/favicon.ico)

## www.ahram.org.eg

## Performing security verification

This website uses a security service to protect against malicious bots. This page is displayed while the website verifies you are not a bot.
```

## https://sabq.org (news, SA)
- **Usable:** True | **HTTP:** 200 | **Latency:** 8676 ms | **Tokens:** 7691 | **Warning:** None | **Error:** None
```
## جميع الأخبار

نشر كل الأخبار المضافة مرتبة من الأحدث إلى الأقدم

[![Image 1: زيلينسكي لـ«بوليتيكو»: إدارة ترامب لا تريد فوز أوكرانيا](https://media.sabq.org/news/2026/12/ecacf142-75a5-4a34-8e4e-bff30951b1a7/w960.webp?v=g1o) العالم جديد ### زيلينسكي لـ«بوليتيكو»: إدارة ترامب لا تريد فوز أوكرانيا قال الرئيس الأوكراني فولوديمير زيلينسكي إن إدارة دونالد ترامب لا تريد انتصار أوكرانيا على روسيا، معتبرًا أن بعض قرارات واشنطن كلّفت أوكرانيين حياتهم. و
```

## https://www.foodics.com/foodics-pricing-ksa/ (saas_pricing, SA)
- **Usable:** True | **HTTP:** 200 | **Latency:** 8361 ms | **Tokens:** 5991 | **Warning:** None | **Error:** None
```
[Skip to content](https://www.foodics.com/foodics-pricing-ksa/#content)

[Saudi Arabia 8001000119](tel:8001000119) | [United Arab Emirates 8003663427](tel:8003663427) | [Egypt 15796](tel:15796) |[Kuwait 22086665](tel:+96522086665) |[Jordan 96264296264](tel:+96264296264)

[![Image 12: foodics logo](https://www.foodics.com/wp-content/uploads/2021/12/foodics-logo.svg)](https://foodics.com/)

*   [Products](https://www.foodics.com/foodics-pricing-ksa
```

## https://salla.com/pricing/ (saas_pricing, SA)
- **Usable:** True | **HTTP:** 200 | **Latency:** 10300 ms | **Tokens:** 55 | **Warning:** This page contains iframe that are currently hidden, consider enabling iframe processing.
This page maybe requiring CAPTCHA, please make sure you are authorized to access this page. | **Error:** None
```
![Image 1: Icon for salla.com](https://salla.com/favicon.ico)

## salla.com

## Performing security verification

This website uses a security service to protect against malicious bots. This page is displayed while the website verifies you are not a bot.
```

## https://paymob.com/en (corporate, EG)
- **Usable:** True | **HTTP:** 200 | **Latency:** 11023 ms | **Tokens:** 6891 | **Warning:** None | **Error:** None
```
[![Image 25: logo](https://paymob.com/_next/static/media/logo.f3f26586.svg)](https://paymob.com/?gl_source=landingpage)

Products

About Us

[Developer Portal](https://developers.paymob.com/hub?gl_source=landingpage)

[Log in/Sign Up Log in/Sign Up](https://paymob.com/auth/sign-up?gl_source=landingpage)

en

![Image 26: flag](https://paymob.com/_next/static/media/egy.d2d42947.svg)

![Image 27: Hero background](https://paymob-website-backend.paymo
```
