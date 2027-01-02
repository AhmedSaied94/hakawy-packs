"""One night for each place that no other place has.

What happens, the two answers and everything that is said come from words/scenes.json, because it
was recorded in exactly these words. Here is the rest: "banter" is which of the two banters of the
place opens the night, or "before" has other recorded lines for it. "answers" has an effect for
each of the two choices, as (number of the choice there, effect); plan.py writes the note under it.

The texts may use the same names in brackets as stories.py. "ends" puts the night at the end of the
place: Matruh is the last place of all. "light" is how the café looks if it is not as at "time".
"""
import json
import pathlib

SCENES = json.loads((pathlib.Path(__file__).parent / "words/scenes.json").read_text())

NIGHTS = {
    "giza": dict(time="day", shape="normal", events=["bus", "cat"], vip=dict(who="star", after=3, double=True), banter=1,
        question="نعمل إيه في الجمل؟", answers=[(0, dict(tips=1.25)), (1, dict(cost=30, patience=1.15))],
        goals=[("vip", "فايق نور جاي يتصوّر مع الجمل: مايستناش أكتر من {n_goal} ثانية"), ("money", "اجمع {n_goal} ج والجمل على الباب")]),
    "qalyubia": dict(time="day", shape="hurry", events=["ball", "cat"], banter=1,
        question="نعمل إيه بالقفصين؟", answers=[(0, dict(cost=25, speed=0.15)), (1, dict(stoves=1))],
        goals=[("sell", "قدّم {drink} مع البرتقان: {orders} {of_it}"), ("serve", "اخدم {orders} قبل ما القفصين يخلصوا")]),
    "monufia": dict(time="day", shape="sprint", events=["cat", "ball"], banter=0,
        question="نقرا رسالة الحمامة؟", answers=[(1, dict(speed=0.18)), (0, dict(gap=0.88))],
        goals=[("run", "اخدم {tables} ورا بعض قبل ما الحمامة ترجع"), ("serve", "اخدم {orders} قبل ما الحمامة ترجع")]),
    "gharbia": dict(time="night", mood="party", shape="families", events=["cat", "ball"], banter=0,
        question="نلاقي أمه إزاي؟", answers=[(0, dict(tips=1.22)), (1, dict(tables=1))],
        goals=[("joy", "خلّي رضا الناس فوق {n_goal}%"), ("tips", "الناس قلبها كبير: اجمع {n_goal} ج بقشيش")]),
    "kafr_elsheikh": dict(time="day", shape="calm", events=["cat", "ball"], banter=0,
        question="نساعد الصياد إزاي؟", answers=[(0, dict(patience=1.1)), (1, dict(bonus=60))],
        goals=[("money", "اجمع {n_goal} ج قبل ما المركب تطلع"), ("run", "اخدم {tables} ورا بعض قبل ما المركب تطلع")]),
    "dakahlia": dict(time="day", shape="craft", events=["cat"], vip=dict(who="gam", after=3, perfect=True), banter=1,
        question="تغنّي إزاي لأول مرة؟", answers=[(1, dict(patience=1.18)), (0, dict(tips=1.18))],
        goals=[("perfect", "صبّ {drinks} مظبوطين قبل ما الأغنية تخلص"), ("sell", "قدّم {orders} {of_it} وهي بتغنّي")]),
    "sharqia": dict(time="day", mood="party", shape="crowd", events=["drum", "cat"], show="singer", banter=0,
        question="نقبل العزومة؟", answers=[(1, dict(patience=1.15)), (0, dict(cost=30, tips=1.3))],
        goals=[("drum", "العزومة جاية بالطبل: اضرب {hits} مظبوطة"), ("serve", "اخدم {orders} قبل الغدا")]),
    "beheira": dict(time="night", shape="families", events=["hawi", "ball"], banter=0,
        question="نعمل إيه بالحجر؟", answers=[(1, dict(tips=1.28)), (0, dict(speed=0.18))],
        goals=[("joy", "الكل بيضحك على الحجر: رضا فوق {n_goal}%"), ("tips", "الكل جاي يقرا الحجر: اجمع {n_goal} ج بقشيش")]),
    "damietta": dict(time="day", shape="craft", events=["cat", "ball"], vip=dict(who="sup", after=3, perfect=True), banter=0,
        question="نعمل إيه في الكرسي؟", answers=[(1, dict(cost=40, tables=1)), (0, dict(patience=1.18))],
        goals=[("perfect", "زي شغل النجار: صبّ {drinks} بالمللي"), ("vip", "الأسطى نجيب مايستناش أكتر من {n_goal} ثانية")]),
    "port_said": dict(time="night", mood="party", shape="long", events=["drum", "dark"], show="singer", banter=0,
        question="الضمّة هتقوم إزاي؟", answers=[(1, dict(gap=0.86)), (0, dict(cost=30, tips=1.25))],
        goals=[("drum", "ردّ على السمسمية: {hits} مظبوطة على الطبلة"), ("serve", "اخدم {orders} قبل ما الضمّة تخلص")]),
    "ismailia": dict(time="day", shape="normal", events=["bus", "goat"], banter=0,
        question="نعمل إيه بالمانجة؟", answers=[(1, dict(speed=0.2)), (0, dict(patience=1.18))],
        goals=[("run", "اخدم {tables} ورا بعض قبل ما المانجة تخلص"), ("lost", "محدش يمشي من غير مانجة: مايمشيش أكتر من {guests}")]),
    "suez": dict(time="night", shape="hurry", events=["dark", "inspector"], vip=dict(who="dabet", after=3), banter=0,
        question="نفرّح البحّار إزاي؟", answers=[(1, dict(patience=1.16)), (0, dict(bonus=70))],
        goals=[("vip", "حضرة الظابط جاي يبارك: مايستناش أكتر من {n_goal} ثانية"), ("lost", "عيد الميلاد للكل: مايمشيش أكتر من {guests}")]),
    "north_sinai": dict(time="night", shape="calm", events=["goat", "dark"], vip=dict(who="oil", after=2, perfect=True), banter=1,
        question="نكرم الضيف إزاي؟", answers=[(0, dict(patience=1.2)), (1, dict(speed=0.16))],
        goals=[("perfect", "صبّ {drinks} مظبوطين على الأصول"), ("joy", "خلّي رضا الضيوف فوق {n_goal}%")]),
    # It was measured as a day, and nothing but the stars needs it to be dark.
    "south_sinai": dict(time="day", light="night", shape="sprint", events=["bus", "cat"], banter=1,
        question="نطفّي نور القهوة؟", answers=[(1, dict(gap=0.86)), (0, dict(tips=1.22))],
        goals=[("serve", "اخدم {orders} تحت النجوم"), ("run", "اخدم {tables} ورا بعض قبل ما زحل يغيب")]),
    "fayoum": dict(time="day", shape="hurry", events=["coal", "goat"], banter=1,
        question="نعمل إيه في البطة؟", answers=[(0, dict(cost=45, stoves=1)), (1, dict(patience=1.17))],
        goals=[("sell", "البطة عجبها {drink}: قدّم {orders} {of_it}"), ("money", "اجمع {n_goal} ج والبطة قاعدة بتبصّ")]),
    "beni_suef": dict(time="day", shape="long", events=["bus", "cat"], banter=0,
        question="نوصّل كلامها لابنها إزاي؟", answers=[(1, dict(bonus=75)), (0, dict(patience=1.18))],
        goals=[("serve", "اخدم {orders} قبل ما الجواب يخلص"), ("joy", "القهوة كلها بتسلّم عليه: رضا فوق {n_goal}%")]),
    "minya": dict(time="night", shape="crowd", events=["dark", "inspector"], vip=dict(who="lift", after=4, double=True), banter=1,
        question="نرسم الحيطة إزاي؟", answers=[(0, dict(stoves=1)), (1, dict(tables=1))],
        goals=[("lost", "كل وش ليه مكان على الحيطة: مايمشيش أكتر من {guests}"), ("vip", "العمدة جاي يترسم: مايستناش أكتر من {n_goal} ثانية")]),
    "assiut": dict(time="night", shape="normal", events=["wind", "cat"], banter=1,
        question="نصالحهم إزاي؟", answers=[(1, dict(gap=0.88)), (0, dict(cost=40, tips=1.32))],
        goals=[("tips", "حلاوة الصلح: اجمع {n_goal} ج بقشيش"), ("money", "اجمع {n_goal} ج في ليلة الصلح")]),
    "sohag": dict(time="night", mood="party", shape="crowd", events=["drum", "goat"], show="singer", banter=1,
        question="النول يروح فين؟", answers=[(0, dict(tips=1.26)), (1, dict(tables=1))],
        goals=[("drum", "الطبلة ماشية مع دقة النول: {hits} مظبوطة"), ("serve", "اخدم {orders} على دقة النول")]),
    "qena": dict(time="day", shape="hurry", events=["coal", "bus"], vip=dict(who="dahab", after=3), banter=0,
        question="نسقي الناس إزاي؟", answers=[(1, dict(speed=0.18)), (0, dict(gap=0.86))],
        goals=[("vip", "الأسطى دهب عطشان: مايستناش أكتر من {n_goal} ثانية"), ("run", "اخدم {tables} ورا بعض ومحدش يعطش")]),
    "luxor": dict(time="night", shape="long", events=["dark", "hawi"], banter=1,
        question="المخرج يصوّر إمتى؟", answers=[(0, dict(tips=1.25)), (1, dict(cost=45, patience=1.2))],
        goals=[("perfect", "صبّ {drinks} مظبوطين قدام الكاميرا"), ("tips", "أهل السيما كرماء: اجمع {n_goal} ج بقشيش")]),
    "aswan": dict(time="night", mood="party", shape="families", events=["drum", "goat"], show="duffs", banter=1,
        question="العيال يرسموا فين؟", answers=[(1, dict(speed=0.12, tips=1.12)), (0, dict(cost=50, patience=1.24))],
        goals=[("joy", "خلّي فرحة الناس فوق {n_goal}%"), ("drum", "الدف بينده والعيال بترسم: {hits} مظبوطة")]),
    "red_sea": dict(time="night", mood="party", shape="crowd", events=["drum", "dark"], show="cassette", vip=dict(who="shaby", after=3, double=True), banter=1,
        question="ننقذ السلحفة إزاي؟", answers=[(1, dict(tables=1)), (0, dict(cost=50, tips=1.38))],
        goals=[("money", "اجمع {n_goal} ج في حفلة السلحفة"), ("vip", "المطرب هيغنّي للسلحفة: مايستناش أكتر من {n_goal} ثانية")]),
    "new_valley": dict(time="day", mood="sand", shape="crowd", events=["wind", "goat"], banter=1,
        question="نطلّع العربية إزاي؟", answers=[(1, dict(cost=45, patience=1.24)), (0, dict(speed=0.16))],
        goals=[("lost", "الطريق كله رمل: مايمشيش أكتر من {guests}"), ("serve", "اخدم {orders} قبل ما الشمس تغيب")]),
    "matrouh": dict(ends=True, time="night", mood="dark", shape="long", events=["dark", "wind"], vip=dict(who="kahr", after=3),
        before=[["boss", "آخر ليلة لينا في {n}. البلد كلها جاية تودّعنا."], ["regular", "هتوحشونا يا ولاد. القهوة دي بقت من أهل البلد."],
                ["waiter", "أنا عندي حاجة في عيني.. لأ مش دموع، دي بهارات."]],
        question="نرد على الرسالة إزاي؟", answers=[(0, dict(torch=1, patience=1.14)), (1, dict(bonus=150))],
        goals=[("serve", "آخر ليلة في الرحلة: اخدم {orders}"), ("vip", "المهندس عادل بينوّر الشط: مايستناش أكتر من {n_goal} ثانية")]),
}


def _in_full(place, night):
    """The night as the others are written in stories.py."""
    there = SCENES[place]["own"]
    choices = [(there["choices"][number]["text"], effect, *there["choices"][number]["reply"]) for number, effect in night["answers"]]
    opening = night["before"] if "before" in night else SCENES[place]["banter"][night["banter"]]
    facts = {key: value for key, value in night.items() if key not in ("answers", "before", "banter")}
    return facts | dict(title=there["title"], talk=opening + there["talk"], choices=choices)


OWN = {place: _in_full(place, night) for place, night in NIGHTS.items()}
