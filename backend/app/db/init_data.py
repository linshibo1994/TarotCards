"""
初始化塔罗牌与基础牌阵数据
"""
from __future__ import annotations
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker
from app.db.database import AsyncSessionLocal
from app.models.models import TarotCard, Spread


# 大阿卡纳数据 (22张)
MAJOR_ARCANA = [
    {
        "code": "major_00",
        "name_cn": "愚者",
        "name_en": "The Fool",
        "arcana_type": "major",
        "suit": None,
        "number": 0,
        "upright_meaning": {
            "general": "新的开始、冒险精神与对未来的信任",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "鲁莽、缺乏计划或逃避现实",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "风",
        "zodiac": None,
        "symbolism": "愚者的象征意义",
        "image_url": "/images/cards/major_00.jpg"
    },
    {
        "code": "major_01",
        "name_cn": "魔术师",
        "name_en": "The Magician",
        "arcana_type": "major",
        "suit": None,
        "number": 1,
        "upright_meaning": {
            "general": "掌控、创造力与把想法落地的能力",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "操纵、虚伪或能力未能发挥",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "火",
        "zodiac": None,
        "symbolism": "魔术师的象征意义",
        "image_url": "/images/cards/major_01.jpg"
    },
    {
        "code": "major_02",
        "name_cn": "女祭司",
        "name_en": "The High Priestess",
        "arcana_type": "major",
        "suit": None,
        "number": 2,
        "upright_meaning": {
            "general": "直觉、潜意识与内在智慧",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "忽视直觉、隐藏真相或情绪压抑",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "水",
        "zodiac": None,
        "symbolism": "女祭司的象征意义",
        "image_url": "/images/cards/major_02.jpg"
    },
    {
        "code": "major_03",
        "name_cn": "女皇",
        "name_en": "The Empress",
        "arcana_type": "major",
        "suit": None,
        "number": 3,
        "upright_meaning": {
            "general": "丰饶、滋养、爱与创造",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "过度依赖、停滞或自我价值感不足",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "土",
        "zodiac": None,
        "symbolism": "女皇的象征意义",
        "image_url": "/images/cards/major_03.jpg"
    },
    {
        "code": "major_04",
        "name_cn": "皇帝",
        "name_en": "The Emperor",
        "arcana_type": "major",
        "suit": None,
        "number": 4,
        "upright_meaning": {
            "general": "秩序、权威、稳定与责任",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "专断、僵化或失去掌控",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "火",
        "zodiac": None,
        "symbolism": "皇帝的象征意义",
        "image_url": "/images/cards/major_04.jpg"
    },
    {
        "code": "major_05",
        "name_cn": "教皇",
        "name_en": "The Hierophant",
        "arcana_type": "major",
        "suit": None,
        "number": 5,
        "upright_meaning": {
            "general": "传统、信念、学习与指引",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "教条、反叛或对权威的质疑",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "土",
        "zodiac": None,
        "symbolism": "教皇的象征意义",
        "image_url": "/images/cards/major_05.jpg"
    },
    {
        "code": "major_06",
        "name_cn": "恋人",
        "name_en": "The Lovers",
        "arcana_type": "major",
        "suit": None,
        "number": 6,
        "upright_meaning": {
            "general": "选择、连接与真诚的契合",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "犹豫、诱惑或关系失衡",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "风",
        "zodiac": None,
        "symbolism": "恋人的象征意义",
        "image_url": "/images/cards/major_06.jpg"
    },
    {
        "code": "major_07",
        "name_cn": "战车",
        "name_en": "The Chariot",
        "arcana_type": "major",
        "suit": None,
        "number": 7,
        "upright_meaning": {
            "general": "意志力、胜利与快速前进",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "失控、方向偏离或冲动",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "水",
        "zodiac": None,
        "symbolism": "战车的象征意义",
        "image_url": "/images/cards/major_07.jpg"
    },
    {
        "code": "major_08",
        "name_cn": "力量",
        "name_en": "Strength",
        "arcana_type": "major",
        "suit": None,
        "number": 8,
        "upright_meaning": {
            "general": "勇气、耐心与温柔的掌控",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "自我怀疑、情绪失控或缺乏耐心",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "火",
        "zodiac": None,
        "symbolism": "力量的象征意义",
        "image_url": "/images/cards/major_08.jpg"
    },
    {
        "code": "major_09",
        "name_cn": "隐者",
        "name_en": "The Hermit",
        "arcana_type": "major",
        "suit": None,
        "number": 9,
        "upright_meaning": {
            "general": "内省、寻找答案与独处的智慧",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "逃避、孤立或迷失方向",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "土",
        "zodiac": None,
        "symbolism": "隐者的象征意义",
        "image_url": "/images/cards/major_09.jpg"
    },
    {
        "code": "major_10",
        "name_cn": "命运之轮",
        "name_en": "Wheel of Fortune",
        "arcana_type": "major",
        "suit": None,
        "number": 10,
        "upright_meaning": {
            "general": "转机、命运的推力与周期变化",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "停滞、逆风或抗拒变化",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "火",
        "zodiac": None,
        "symbolism": "命运之轮的象征意义",
        "image_url": "/images/cards/major_10.jpg"
    },
    {
        "code": "major_11",
        "name_cn": "正义",
        "name_en": "Justice",
        "arcana_type": "major",
        "suit": None,
        "number": 11,
        "upright_meaning": {
            "general": "公平、因果与理性的选择",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "偏见、不公或逃避责任",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "风",
        "zodiac": None,
        "symbolism": "正义的象征意义",
        "image_url": "/images/cards/major_11.jpg"
    },
    {
        "code": "major_12",
        "name_cn": "倒吊人",
        "name_en": "The Hanged Man",
        "arcana_type": "major",
        "suit": None,
        "number": 12,
        "upright_meaning": {
            "general": "暂停、牺牲与换位思考",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "无意义的拖延或执念",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "水",
        "zodiac": None,
        "symbolism": "倒吊人的象征意义",
        "image_url": "/images/cards/major_12.jpg"
    },
    {
        "code": "major_13",
        "name_cn": "死神",
        "name_en": "Death",
        "arcana_type": "major",
        "suit": None,
        "number": 13,
        "upright_meaning": {
            "general": "结束与重生，旧事物的落幕",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "抗拒改变、停滞或拖着不放",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "水",
        "zodiac": None,
        "symbolism": "死神的象征意义",
        "image_url": "/images/cards/major_13.jpg"
    },
    {
        "code": "major_14",
        "name_cn": "节制",
        "name_en": "Temperance",
        "arcana_type": "major",
        "suit": None,
        "number": 14,
        "upright_meaning": {
            "general": "平衡、疗愈与和谐整合",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "失衡、极端或沟通不畅",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "火",
        "zodiac": None,
        "symbolism": "节制的象征意义",
        "image_url": "/images/cards/major_14.jpg"
    },
    {
        "code": "major_15",
        "name_cn": "恶魔",
        "name_en": "The Devil",
        "arcana_type": "major",
        "suit": None,
        "number": 15,
        "upright_meaning": {
            "general": "欲望、束缚与阴影的显现",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "挣脱束缚、觉醒与重获自由",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "土",
        "zodiac": None,
        "symbolism": "恶魔的象征意义",
        "image_url": "/images/cards/major_15.jpg"
    },
    {
        "code": "major_16",
        "name_cn": "高塔",
        "name_en": "The Tower",
        "arcana_type": "major",
        "suit": None,
        "number": 16,
        "upright_meaning": {
            "general": "突变、崩塌与真相揭示",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "延迟的危机或拒绝改变",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "火",
        "zodiac": None,
        "symbolism": "高塔的象征意义",
        "image_url": "/images/cards/major_16.jpg"
    },
    {
        "code": "major_17",
        "name_cn": "星星",
        "name_en": "The Star",
        "arcana_type": "major",
        "suit": None,
        "number": 17,
        "upright_meaning": {
            "general": "希望、灵感与内在疗愈",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "失望、信念动摇或过度理想化",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "风",
        "zodiac": None,
        "symbolism": "星星的象征意义",
        "image_url": "/images/cards/major_17.jpg"
    },
    {
        "code": "major_18",
        "name_cn": "月亮",
        "name_en": "The Moon",
        "arcana_type": "major",
        "suit": None,
        "number": 18,
        "upright_meaning": {
            "general": "迷雾、潜意识与情绪波动",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "迷雾散去、真相浮现",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "水",
        "zodiac": None,
        "symbolism": "月亮的象征意义",
        "image_url": "/images/cards/major_18.jpg"
    },
    {
        "code": "major_19",
        "name_cn": "太阳",
        "name_en": "The Sun",
        "arcana_type": "major",
        "suit": None,
        "number": 19,
        "upright_meaning": {
            "general": "成功、喜悦与清晰的能量",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "短暂低迷、过度自信或乐观不足",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "火",
        "zodiac": None,
        "symbolism": "太阳的象征意义",
        "image_url": "/images/cards/major_19.jpg"
    },
    {
        "code": "major_20",
        "name_cn": "审判",
        "name_en": "Judgement",
        "arcana_type": "major",
        "suit": None,
        "number": 20,
        "upright_meaning": {
            "general": "觉醒、召唤与新的阶段",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "逃避呼唤、犹豫不决或自我否定",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "火",
        "zodiac": None,
        "symbolism": "审判的象征意义",
        "image_url": "/images/cards/major_20.jpg"
    },
    {
        "code": "major_21",
        "name_cn": "世界",
        "name_en": "The World",
        "arcana_type": "major",
        "suit": None,
        "number": 21,
        "upright_meaning": {
            "general": "完成、圆满与新的旅程起点",
            "love": "在感情方面的正位含义",
            "career": "在事业方面的正位含义",
            "keywords": ["关键词1", "关键词2", "关键词3"]
        },
        "reversed_meaning": {
            "general": "未完成、停滞或最后关卡的挑战",
            "love": "在感情方面的逆位含义",
            "career": "在事业方面的逆位含义",
            "keywords": ["逆位关键词1", "逆位关键词2"]
        },
        "element": "土",
        "zodiac": None,
        "symbolism": "世界的象征意义",
        "image_url": "/images/cards/major_21.jpg"
    },
]

# 小阿卡纳数据生成函数
def generate_minor_arcana():
    """生成 56 张小阿卡纳"""
    suits_data = [
        ("wands", "权杖", "火", "行动与创造力"),
        ("cups", "圣杯", "水", "情感与关系"),
        ("swords", "宝剑", "风", "思维与冲突"),
        ("pentacles", "星币", "土", "物质与现实"),
    ]
    
    ranks = [
        (1, "王牌", "Ace"),
        (2, "二", "Two"),
        (3, "三", "Three"),
        (4, "四", "Four"),
        (5, "五", "Five"),
        (6, "六", "Six"),
        (7, "七", "Seven"),
        (8, "八", "Eight"),
        (9, "九", "Nine"),
        (10, "十", "Ten"),
        (11, "侍从", "Page"),
        (12, "骑士", "Knight"),
        (13, "皇后", "Queen"),
        (14, "国王", "King"),
    ]
    
    cards = []
    for suit, suit_cn, element, domain in suits_data:
        for num, rank_cn, rank_en in ranks:
            cards.append({
                "code": f"{suit}_{num:02d}",
                "name_cn": f"{suit_cn}{rank_cn}",
                "name_en": f"{rank_en} of {suit.title()}",
                "arcana_type": "minor",
                "suit": suit,
                "number": num,
                "upright_meaning": {
                    "general": f"{domain}的{rank_cn}正位含义",
                    "love": "爱情方面的正位含义",
                    "career": "事业方面的正位含义",
                    "keywords": ["关键词1", "关键词2"]
                },
                "reversed_meaning": {
                    "general": f"{domain}的{rank_cn}逆位含义",
                    "love": "爱情方面的逆位含义",
                    "career": "事业方面的逆位含义",
                    "keywords": ["逆位关键词1", "逆位关键词2"]
                },
                "element": element,
                "zodiac": None,
                "symbolism": f"小阿卡纳{suit_cn}牌组的{rank_cn}",
                "image_url": f"/images/cards/{suit}_{num:02d}.jpg"
            })
    return cards

MINOR_ARCANA = generate_minor_arcana()
ALL_CARDS = MAJOR_ARCANA + MINOR_ARCANA

# 基础牌阵数据
SPREADS = [
    {
        "name": "single",
        "display_name": "单张牌",
        "card_count": 1,
        "positions": [
            {"position": 1, "meaning": "指引", "description": "当下最重要的能量与提示"}
        ],
        "description": "快速获取每日指引或简单问题的答案",
        "difficulty": "easy",
        "best_for": ["日常指引", "是非题"]
    },
    {
        "name": "three_card",
        "display_name": "三张牌",
        "card_count": 3,
        "positions": [
            {"position": 1, "meaning": "过去", "description": "事件的起因或过去的能量"},
            {"position": 2, "meaning": "现在", "description": "当前的状况与核心课题"},
            {"position": 3, "meaning": "未来", "description": "可能的发展方向与结果"}
        ],
        "description": "经典过去-现在-未来时间线分析",
        "difficulty": "easy",
        "best_for": ["时间线分析", "简单问题"]
    },
    {
        "name": "celtic_cross",
        "display_name": "凯尔特十字",
        "card_count": 10,
        "positions": [
            {"position": 1, "meaning": "现状", "description": "当前的核心状况"},
            {"position": 2, "meaning": "阻碍/助力", "description": "面对的挑战或可利用的资源"},
            {"position": 3, "meaning": "根源", "description": "潜意识或问题的根基"},
            {"position": 4, "meaning": "过去", "description": "最近的影响或刚发生的事件"},
            {"position": 5, "meaning": "目标", "description": "显意识的追求或可能结果"},
            {"position": 6, "meaning": "未来", "description": "即将发生的趋势或事件"},
            {"position": 7, "meaning": "自我", "description": "当事人的态度或内心状态"},
            {"position": 8, "meaning": "环境", "description": "外部环境与他人影响"},
            {"position": 9, "meaning": "希望/恐惧", "description": "内心的期待或担忧"},
            {"position": 10, "meaning": "结果", "description": "事件的走向或最终结果"}
        ],
        "description": "经典 10 张牌阵，全面剖析复杂问题",
        "difficulty": "advanced",
        "best_for": ["复杂问题", "全局分析", "深度洞察"]
    }
]


async def init_tarot_data(session_factory: async_sessionmaker[AsyncSession] | None = None):
    """
    初始化塔罗牌和牌阵数据
    
    Args:
        session_factory: 可选的 session maker，测试场景下可注入自定义数据库
    """
    session_maker = session_factory or AsyncSessionLocal
    async with session_maker() as db:
        try:
            # 检查是否已有数据
            card_count_result = await db.execute(select(func.count(TarotCard.id)))
            card_count = card_count_result.scalar_one()

            # 查询已存在的牌阵名称，避免重复插入
            existing_spreads_result = await db.execute(select(Spread.name))
            existing_spreads = {row[0] for row in existing_spreads_result.all()}
            
            # 插入塔罗牌数据
            if card_count == 0:
                for card_data in ALL_CARDS:
                    db.add(TarotCard(**card_data))
                print(f"✓ 已初始化 {len(ALL_CARDS)} 张塔罗牌")
            
            # 插入牌阵数据
            new_spread_count = 0
            for spread_data in SPREADS:
                if spread_data["name"] not in existing_spreads:
                    db.add(Spread(**spread_data))
                    new_spread_count += 1
            if new_spread_count:
                print(f"✓ 已新增 {new_spread_count} 个牌阵")
            
            if card_count == 0 or new_spread_count > 0:
                await db.commit()
                
        except Exception as e:
            await db.rollback()
            print(f"✗ 初始化数据失败: {e}")
            raise
