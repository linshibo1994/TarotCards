import random
from typing import List, Any

def fisher_yates_shuffle(items: List[Any]) -> List[Any]:
    """
    Fisher-Yates 洗牌算法
    时间复杂度: O(n)
    空间复杂度: O(n)
    """
    arr = items.copy()
    for i in range(len(arr) - 1, 0, -1):
        j = random.randint(0, i)
        arr[i], arr[j] = arr[j], arr[i]
    return arr

def draw_cards_with_position(cards: List[Any], count: int) -> List[dict]:
    """
    抽取指定数量的牌，并随机决定正逆位
    
    Args:
        cards: 所有塔罗牌列表
        count: 需要抽取的牌数
    
    Returns:
        包含牌信息和正逆位的列表
    """
    shuffled = fisher_yates_shuffle(cards)
    drawn = shuffled[:count]
    result = []
    for card in drawn:
        result.append({
            "card": card,
            "is_reversed": random.random() > 0.5
        })
    return result
