import pandas as pd
import random

products = ["product", "item", "device", "service"]
adjectives = ["amazing", "great", "excellent", "fantastic", "good"]
fraud_words = ["buy now", "limited offer", "best ever", "must buy", "100% guaranteed"]

data = []

# Legit reviews
for i in range(5000):
    review = f"This {random.choice(products)} is {random.choice(adjectives)}"
    data.append([review, 0])

# Fraud reviews
for i in range(500):
    review = f"{random.choice(fraud_words)} {random.choice(products)}"
    data.append([review, 1])

df = pd.DataFrame(data, columns=["review", "label"])
df.to_csv("reviews.csv", index=False)

print("Dataset generated successfully!")