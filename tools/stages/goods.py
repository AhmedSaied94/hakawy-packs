"""What the shop sells, in which pack it comes and after how many nights won.

Prices are not here: prices.py finds them from what a player earns.
"""

# id: (name, note, shelf, look, effect of one level, nights won before each level, weight of the price)
TOOLS = {
    "slip": ("شبشب زيكا", "زيكا يجري أسرع", None, dict(speed=0.13), [0, 4, 22, 70, 176, 260, 308], 1.0),
    "tray": ("صينية نحاس", "زيكا يشيل طلب زيادة", None, dict(tray=1), [0, 6, 34, 118, 224], 1.1),
    "grind": ("مطحنة بن", "كل الطلبات تجهز أسرع", "grinder", dict(brewing=0.9), [2, 10, 52, 166, 257, 305], 1.1),
    "table": ("ترابيزة وكراسي", "مكان لزباين زيادة. القهوة تساع 8", None, dict(tables=1), [3, 11, 28], 1.2),
    "stove": ("وابور تاني", "طلب زيادة على النار في نفس الوقت", "stove", dict(stoves=1), [4, 17, 94, 202, 286], 1.2),
    "lantern": ("فوانيس نحاس", "القهوة تنوّر لما الكهربا تقطع", "lanterns", dict(torch=1), [5], 0.8),
    "fan": ("مروحة سقف", "الجو يروق، والزبون يستنى أكتر", "fan", dict(patience=1.07), [6, 40, 142, 227, 275], 1.0),
    "cush": ("كراسي بمساند", "الزبون يرتاح ويطلب تاني وتالت", "cushions", dict(rounds=0.1), [7, 58, 173, 269], 1.0),
    "till": ("ماكينة حساب", "البقشيش يزيد", "till", dict(tips=1.1), [8, 82, 179, 263, 311], 1.0),
    "tv": ("تليفزيون", "زباين أكتر تيجي على الماتش", "tv", dict(gap=0.95), [10, 106, 221], 1.1),
    "grill": ("شواية فحم", "عم صابر يشوي، وأكلات جديدة تنزل المنيو", "grill", dict(brewing=0.97), [13, 154, 238], 1.3),
    "case": ("فاترينة حلويات", "تتفرج عليها، وحلويات جديدة تنزل المنيو", "case", dict(tips=1.04), [18, 64, 214], 1.2),
    "helper": ("سمير، صبي تاني", "ياخد الطلبات لو نسيت ترابيزة", "helper", dict(helper=1), [46, 190, 272], 1.6),
    "cashier": ("عواطف على الكاشير", "تحاسب الزباين لو انشغلت", "cashier", dict(cashier=1), [130, 250, 298], 1.6),
}

# id: (order of the place that brings it, name, note, look, effect, weight of the price)
DECOR = {
    "plants": (5, "زرع بلدي", "ريحة الريحان، والزبون يستنى أكتر", dict(patience=1.03), 1.0),
    "lights": (6, "زينة المولد", "الناس تتبسط وتزوّد البقشيش", dict(tips=1.05), 1.0),
    "sign": (10, "يافطة نيون", "تتشاف من آخر الشارع، وزباين أكتر تيجي", dict(gap=0.97), 1.1),
    "gramophone": (13, "جرامافون", "الأغنية تطوّل، والزبون يستنى معاها", dict(patience=1.04), 1.1),
    "lamps": (17, "عمدان نور قديمة", "الرصيف ينوّر، والبقشيش يزيد", dict(tips=1.05), 1.1),
    "rug": (21, "سجادة أخميم", "القعدة تدفى، والزبون يطلب تاني", dict(rounds=0.05), 1.1),
    "fountain": (25, "نافورة رخام", "صوت المية يروّق أي حد", dict(patience=1.05), 1.3),
}

# What each place teaches, in order. id: (price, what must be bought first)
RECIPES = {
    "cairo": {"yansoon": (14, {}), "helba": (18, {}), "mahwg": (24, {"grind": 1})},
    "alex": {"kebda": (40, {"grill": 1}), "icecream": (42, {"case": 1})},
    "giza": {"hawawshi": (45, {"grill": 1}), "feshar": (30, {"case": 1})},
    "qalyubia": {"portoqan": (32, {}), "farawla": (38, {})},
    "monufia": {"gawafa": (36, {})},
    "gharbia": {"mokas": (40, {}), "basbosa": (46, {"case": 2})},
    "kafr_elsheikh": {"rozlaban": (50, {"case": 2}), "moz": (40, {})},
    "dakahlia": {"fiteer": (62, {}), "mahal": (48, {"case": 2})},
    "sharqia": {"erksous": (38, {}), "termes": (34, {})},
    "beheira": {"batikh": (46, {})},
    "damietta": {"zalabia": (54, {}), "konafa": (66, {"case": 2})},
    "port_said": {"nescafe": (46, {}), "capp": (54, {"grind": 3})},
    "ismailia": {"mango": (54, {})},
    "suez": {"kharoub": (44, {}), "kofta": (82, {"grill": 2})},
    "north_sinai": {"cinn": (50, {})},
    "south_sinai": {"greent": (46, {}), "shish": (90, {"grill": 2})},
    "fayoum": {"farkha": (112, {"grill": 2})},
    "beni_suef": {"zabado": (54, {}), "omali": (74, {"case": 2})},
    "minya": {"torta": (80, {"case": 3})},
    "assiut": {"roman": (64, {}), "hotch": (70, {})},
    "sohag": {"sogok": (84, {"grill": 3})},
    "qena": {"asab": (58, {})},
    "luxor": {"cocktail": (84, {})},
    "aswan": {"karkade": (62, {}), "sobia": (64, {})},
    "red_sea": {"icecof": (80, {"grind": 5})},
    "new_valley": {"tamr": (66, {})},
    "matrouh": {"kebab": (132, {"grill": 3}), "lebb": (52, {})},
}
# How many nights of the place must be won before each recipe is for sale.
RECIPE_NIGHTS = {"cairo": [1, 5, 9]}
RECIPE_NIGHTS_ELSEWHERE = [2, 7]
RECIPE_EFFECT = dict(tips=1.01)
RECIPE_WEIGHT = 0.8

# Food is not among the thirty drinks of Cairo. id: (name, seconds to make, cup, colour)
FOODS = {
    "kebda": ("كبدة إسكندراني", 3.0, "plate", "7a3a22"), "icecream": ("آيس كريم", 1.8, "bowl", "f7d6e0"),
    "hawawshi": ("حواوشي", 3.4, "plate", "b8763a"), "feshar": ("فشار", 1.6, "bowl", "fff3cf"),
    "mokas": ("مكسرات", 1.4, "bowl", "b07a48"), "basbosa": ("بسبوسة", 1.8, "slice", "d8963a"),
    "rozlaban": ("رز بلبن", 2.2, "bowl", "fff6e6"), "fiteer": ("فطير مشلتت", 3.4, "slice", "e0b060"),
    "mahal": ("مهلبية", 2.0, "bowl", "fffaf0"), "termes": ("ترمس", 1.3, "bowl", "f0cf50"),
    "zalabia": ("لقمة القاضي", 2.8, "bowl", "c9822e"), "konafa": ("كنافة", 3.2, "slice", "e08a28"),
    "kofta": ("كفتة", 4.2, "plate", "6e3a22"), "shish": ("شيش طاووق", 4.4, "plate", "e0a040"),
    "farkha": ("نص فرخة", 5.2, "plate", "b8682a"), "omali": ("أم علي", 3.4, "bowl", "e8c890"),
    "torta": ("تورتة", 1.8, "slice", "f4a8b8"), "sogok": ("سجق", 3.6, "plate", "8a3a22"),
    "kebab": ("كباب", 5.0, "plate", "7a4428"), "lebb": ("لب", 1.2, "bowl", "e8dcc0"),
}
FEMININE = {"kebda", "basbosa", "mokas", "mahal", "zalabia", "konafa", "kofta", "torta", "helba", "gawafa", "farawla", "cinn", "sobia", "mahwg"}

# What everything is made of: an id of "goods" in accounts.json of Cairo to its drinks and dishes.
MADE_OF = {
    "tea": "tea mint karkade yansoon helba greent", "coffee": "coffee nescafe capp mahwg icecof",
    "milk": "sahlab cinn sobia basbosa omali hotch rozlaban konafa zabado mahal zalabia fiteer", "coal": "shisha",
    "fruit": "lemon mango tamr asab gawafa farawla kharoub erksous batikh portoqan moz roman cocktail",
    "food": "hawawshi sogok kofta kebda shish farkha kebab", "nuts": "lebb termes feshar mokas", "sweets": "icecream torta",
}
# The part of its price that it costs to make something.
MAKING_SHARE = 0.22

# The guest who lives there. place: (id, name, patience, tips)
LOCALS = {
    "alex": ("fol", "بتاعة الفل", 1.1, 1.0), "giza": ("star", "فايق نور", 0.9, 2.0), "qalyubia": ("veg", "بتاع الخضار", 1.1, 0.9),
    "monufia": ("karo", "عم حسنين", 1.3, 0.8), "gharbia": ("candy", "بتاع غزل البنات", 1.1, 1.0), "kafr_elsheikh": ("roba", "بتاع الروبابيكيا", 1.2, 0.7),
    "dakahlia": ("gam", "أم سماح", 1.0, 1.3), "sharqia": ("erk", "بتاع العرقسوس", 1.2, 1.0), "beheira": ("ara", "الأراجوز", 0.8, 1.2),
    "damietta": ("sup", "الأسطى نجيب", 0.95, 1.4), "port_said": ("drum", "ريّس السمسمية", 1.1, 1.3), "ismailia": ("kid", "حمادة", 0.8, 0.6),
    "suez": ("dabet", "حضرة الظابط", 0.75, 1.3), "north_sinai": ("oil", "الشيخ سالم", 1.5, 1.5), "south_sinai": ("bol", "طارق الغطاس", 1.0, 1.4),
    "fayoum": ("gas", "بتاع الأنابيب", 1.0, 0.9), "beni_suef": ("hay", "أستاذ فوزي", 1.2, 0.8), "minya": ("lift", "العمدة", 0.9, 2.0),
    "assiut": ("awad", "الحاج عوض", 1.3, 1.4), "sohag": ("miz", "ريّس المزمار", 1.1, 1.2), "qena": ("dahab", "الأسطى دهب", 1.0, 1.2),
    "luxor": ("abdo", "عم عبده", 1.3, 1.1), "aswan": ("nub", "عم إدريس", 1.4, 1.5), "red_sea": ("shaby", "المطرب الشعبي", 0.9, 1.9),
    "new_valley": ("nub2", "عم بكري", 1.5, 1.2), "matrouh": ("kahr", "المهندس عادل", 1.0, 1.6),
}
# People who are drawn under another name in the old game.
BODIES = {"abdo": "beg"}
# People of the café and of some nights, who come with Cairo.
CAIRO_PEOPLE = {
    "seha": dict(name="دكتورة نجلاء"), "hawi": dict(name="الحاوي", patience=1.2, tips=1.2),
    "samir": dict(name="سمير"), "awatef": dict(name="عواطف"),
    # The landlord. He comes from Assiut, and is a guest there.
    "awad": dict(name="الحاج عوض", patience=1.3, tips=1.4),
}
