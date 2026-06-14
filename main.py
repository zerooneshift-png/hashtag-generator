"""
Hashtag Generator - Generate relevant hashtags for social media.
"""
import random
from typing import List

class HashtagGenerator:
    CATS = {
        "tech": ["#Tech","#AI","#Programming","#Developer","#Coding","#Python","#Innovation"],
        "business": ["#Business","#Startup","#Marketing","#Growth","#Success","#Entrepreneur"],
        "fitness": ["#Fitness","#Health","#Workout","#Motivation","#Wellness","#Training"],
        "travel": ["#Travel","#Adventure","#Wanderlust","#Explore","#Nature","#Photography"],
        "food": ["#Food","#Recipe","#Cooking","#Delicious","#Foodie","#Tasty"],
    }

    def generate(self, topic: str, count: int = 10) -> List[str]:
        tags = []
        for cat, ht in self.CATS.items():
            if cat in topic.lower() or not tags: tags.extend(ht)
        random.shuffle(tags)
        return tags[:count]

    def for_post(self, content: str) -> str:
        return " ".join(self.generate(content))

if __name__ == "__main__":
    g = HashtagGenerator()
    print(g.for_post("New Python project launched!"))
