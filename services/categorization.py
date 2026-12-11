CATEGORY_KEYWORDS = {
    "grocery": ["rice", "wheat", "dal", "sugar", "salt", "oil", "atta", "flour", "grocery"],
    "dairy": ["milk", "curd", "yogurt", "butter", "cheese", "paneer"],
    "pharmacy": ["tablet", "medicine", "medicines", "medicine", "bandage", "pharmacy"],
    "personal_care": ["toothpaste", "soap", "shampoo", "toothbrush", "lotion"],
    "stationery": ["notebook", "pen", "pencil", "book", "paper", "stationery"],
    "clothing": ["shirt", "pants", "dress", "clothes", "clothing"],
}


def categorize_item(item_name: str) -> str:
    text = item_name.lower()
    for category, keywords in CATEGORY_KEYWORDS.items():
        if any(word in text for word in keywords):
            return category
    return "other"
