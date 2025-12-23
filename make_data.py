import pandas as pd
import random

# Settings for 350 rows
NUM_ROWS = 350
products = {
    "P101": "Smart OLED TV",
    "P102": "Pro Noise-Canceling Headphones",
    "P103": "Ergonomic Gaming Chair",
    "P104": "Mechanical Wireless Keyboard"
}
sellers = ["AlphaTech", "BetaGoods", "GammaStore", "DeltaElectronics"]

# Realistic review snippets for LLM analysis
good_reviews = [
    "Excellent product, arrived on time and works perfectly.",
    "Highly recommend this seller, packaging was very secure.",
    "Best price I found online. Authentic item and fast shipping.",
    "Very satisfied with the purchase. The quality is top-notch."
]
bad_reviews = [
    "Product is okay but the seller was very rude in messages.",
    "Delivery took 3 weeks. I am not happy with the service.",
    "The box was crushed when it arrived. Poor packaging by seller.",
    "Avoid this vendor. They sent the wrong color and won't reply."
]

data = []

for _ in range(NUM_ROWS):
    p_id = random.choice(list(products.keys()))
    s_name = random.choice(sellers)
    
    # Randomly decide if it's a positive or negative review
    if random.random() > 0.3: # 70% positive reviews
        text = random.choice(good_reviews)
        rating = random.randint(4, 5)
    else: # 30% negative reviews
        text = random.choice(bad_reviews)
        rating = random.randint(1, 3)
        
    data.append({
        "product_id": p_id,
        "product_name": products[p_id],
        "seller_name": s_name,
        "price": round(random.uniform(100, 600), 2),
        "star_rating": rating,
        "review_text": text
    })

# Save to CSV
df = pd.DataFrame(data)
df.to_csv("reviews.csv", index=False)
print(f"✅ Created 'reviews.csv' with {len(df)} rows!")