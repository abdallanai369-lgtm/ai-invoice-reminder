# -*- coding: utf-8 -*-
"""
سكربت تذكير الفواتير والمتأخرات — نموذج توضيحي (Demo)
TITAN Digital

السكربت ده بيجهّز رسالة واتساب جاهزة للعميل من بيانات بتدخلها إنت.
نموذج توضيحي (Demo) — التوليد هنا بقوالب جاهزة لتوضيح الفكرة. النسخة الحقيقية تتصل بواتساب وتولّد الردود بالذكاء الاصطناعي.

النسخة الحقيقية بتتعمل حسب الطلب: بتتربط بواتساب النشاط وبتشتغل تلقائي.
مافيش أي مفاتيح أو بيانات سرية هنا، ومافيش أي رسالة بتتبعت فعليًا.
"""


def generate(v):
    stage = v['stage'].strip()
    head = {
        'ودي': "تذكير ودي 🌹",
        'ثاني': "تذكير ثاني — مهم",
        'نهائي': "تذكير أخير قبل اتخاذ إجراء",
    }.get(stage, "تذكير ودي 🌹")
    tone = "نعلم إن الزحمة بتاكل المواعيد، فحبينا نفتكرك بهدوء" if stage == 'ودي' else \
           "لسه الفاتورة معلقة، وهنقدّر لو تتسدد خلال ٣ أيام عمل" if stage == 'ثاني' else \
           "للأسف لو ماوصلناش رد خلال ٤٨ ساعة هنضطر نوقف الخدمة مؤقتًا لحد التسوية"
    return (
        f"{head}\n\n"
        f"أهلًا يا {v['cname']},\n"
        f"معاك {v['biz']}.\n\n"
        f"الفاتورة بقيمة {v['amount']} كان استحقاقها {v['due']}.\n"
        f"{tone}.\n\n"
        "لو السداد اتعمل بالفعل، متشكرين وابعتلنا إيصال التحويل عشان نحدّث الحساب.\n"
        "ولو محتاجين تسهيلات أو تقسيط، كلمونا وهنتفق. 🤝"
    )


FIELDS = [('cname', 'اسم العميل', 'شركة المستقبل'), ('biz', 'اسم شركتك', 'مكتب النور للمحاسبة'), ('amount', 'قيمة الفاتورة', '٧٬٥٠٠ جنيه'), ('due', 'تاريخ الاستحقاق', '١ ديسمبر'), ('stage', 'مرحلة التذكير (ودي / ثاني / نهائي)', 'ودي')]


# ---------------- أدوات التشغيل (v7) ----------------

import argparse
import json

TITLE = 'سكربت تذكير الفواتير والمتأخرات'


def clean(values):
    """تنضيف المدخلات: شيل المسافات والسطور الزايدة وحد أقصى ١٦٠ حرف لكل خانة."""
    out = {}
    for key, _, sample in FIELDS:
        raw = " ".join(str(values.get(key, "")).split())[:160]
        out[key] = raw or sample
    return out


def sample_values():
    return {key: sample for key, _, sample in FIELDS}


def collect_interactive():
    print("=" * 50)
    print(f"  {TITLE} - ديمو")
    print("  اضغط Enter لقبول القيمة المكتوبة بين قوسين")
    print("=" * 50)
    values = {}
    for key, label, sample in FIELDS:
        try:
            raw = input(f"{label} [{sample}]: ")
        except EOFError:
            raw = ""
        values[key] = raw
    return clean(values)


def emit(values, count=1, out_path=None, as_json=False):
    count = max(1, min(int(count), 50))
    messages = [generate(values) for _ in range(count)]
    if as_json:
        payload = json.dumps({"values": values, "messages": messages}, ensure_ascii=False, indent=2)
    else:
        parts = []
        for i, msg in enumerate(messages, 1):
            header = f"----- الرسالة {i} -----" if count > 1 else "----- الرسالة الجاهزة -----"
            parts.append(header + "\n\n" + msg)
        payload = "\n\n".join(parts)
    if out_path:
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(payload + "\n")
        print(f"اتحفظ الناتج في: {out_path}")
    else:
        print("\n" + payload + "\n")
    return messages


def main(argv=None):
    parser = argparse.ArgumentParser(description=TITLE)
    parser.add_argument("--demo", action="store_true", help="تشغيل فوري بالقيم المثالية من غير أسئلة")
    parser.add_argument("--count", type=int, default=1, help="عدد الرسائل المطلوب توليدها (1-50)")
    parser.add_argument("--out", metavar="FILE", help="احفظ الناتج في ملف بدل الطباعة على الشاشة")
    parser.add_argument("--json", action="store_true", help="الناتج بصيغة JSON للربط مع أنظمة تانية")
    args = parser.parse_args(argv)
    values = sample_values() if args.demo else collect_interactive()
    emit(values, count=args.count, out_path=args.out, as_json=args.json)
    if not args.json and not args.out:
        print("انسخ الرسالة وابعتها من واتساب بتاعك.")


if __name__ == "__main__":
    main()
