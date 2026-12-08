import random

MENUS = {
    "한식": ["김치찌개", "된장찌개", "비빔밥", "제육볶음", "불고기", "순두부찌개", "냉면", "갈비탕", "칼국수"],
    "중식": ["짜장면", "짬뽕", "탕수육", "마파두부", "볶음밥"],
    "일식": ["초밥", "돈카츠", "라멘", "우동", "규동"],
    "양식": ["파스타", "피자", "햄버거", "리조또", "샐러드"],
    "분식": ["떡볶이", "김밥", "라볶이", "순대", "쫄면"],
}


def recommend(category: str | None = None) -> tuple[str, str]:
    """카테고리(없으면 전체)에서 메뉴 하나를 무작위로 골라 (카테고리, 메뉴)를 반환한다."""
    if category is None:
        category = random.choice(list(MENUS))
    return category, random.choice(MENUS[category])


def main():
    categories = list(MENUS)
    print("🍱 오늘 점심 뭐 먹지?")
    print("0. 아무거나")
    for i, name in enumerate(categories, 1):
        print(f"{i}. {name}")

    while True:
        choice = input("\n카테고리 번호를 고르세요 (q: 종료): ").strip()
        if choice.lower() == "q":
            print("맛있게 드세요! 👋")
            break
        if not choice.isdigit() or not 0 <= int(choice) <= len(categories):
            print("올바른 번호를 입력해 주세요.")
            continue

        selected = None if choice == "0" else categories[int(choice) - 1]
        category, menu = recommend(selected)
        print(f"👉 오늘의 추천: [{category}] {menu}")


if __name__ == "__main__":
    main()
