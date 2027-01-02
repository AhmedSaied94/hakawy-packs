"""What changes in the nights of Cairo and Alexandria. Their words are in words/.

shape and events work like in stories.py, but here every event has its second. shows is who performs, and
when. chats is when a banter from words/scenes.json is heard, and which.
"""

CAIRO = [
    {}, {}, {}, dict(perfect=0.55, chats=[(38, 0)]), {}, dict(shows=[("duffs", 5)]), {}, dict(shows=[("cassette", 3), ("cassette", 56)]), {},
    dict(events=[("inspector", 22), ("cat", 55)], goal=dict(kind="lost", text="المفتشة بتعدّ: مايمشيش أكتر من {guests}"), chats=[(40, 1)]),
    dict(chats=[(42, 2)]), dict(shows=[("duffs", 42)]),
]

_WITH_LOCAL = dict(people=["fol"])

ALEX = [
    dict(shape="normal", **_WITH_LOCAL),
    dict(shape="normal", menu=["kebda", "kebda", "kebda"], goal=dict(kind="sell", drink="kebda", text="الصيادين جعانين: قدّم {orders} كبدة"), **_WITH_LOCAL),
    dict(shape="crowd", menu=["kebda"], chats=[(38, 2)], **_WITH_LOCAL),
    dict(shape="hurry", menu=["kebda"], chats=[(32, 0)], **_WITH_LOCAL),
    dict(shape="families", menu=["icecream"], shows=[("duffs", 36)], **_WITH_LOCAL),
    dict(shape="sprint", menu=["kebda"], goal=dict(kind="run", text="اخدم {tables} ورا بعض قبل خط النهاية"), events=[("ball", 18), ("cat", 42)], **_WITH_LOCAL),
    dict(shape="normal", menu=["icecream"], goal=dict(kind="tips", text="القطط بتضحّك الناس: اجمع {n} ج بقشيش"), **_WITH_LOCAL),
    dict(shape="craft", menu=["icecream"], perfect=0.5, **_WITH_LOCAL),
    dict(shape="long", menu=["kebda", "icecream"], **_WITH_LOCAL),
    dict(shape="families", menu=["icecream"], shows=[("duffs", 5)], **_WITH_LOCAL),
    dict(shape="hurry", menu=["kebda", "icecream"], events=[("ball", 26), ("cat", 56)], chats=[(40, 1)], **_WITH_LOCAL),
    dict(shape="crowd", menu=["kebda", "icecream"], shows=[("duffs", 52)], **_WITH_LOCAL),
]
