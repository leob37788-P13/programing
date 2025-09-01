class Recommender:
    def __init__(self, items):
        self.items = items

    def recommend_items(self, user_preferences):
        recommended = []
        for item in self.items:
            if any(pref in item for pref in user_preferences):
                recommended.append(item)
        return recommended