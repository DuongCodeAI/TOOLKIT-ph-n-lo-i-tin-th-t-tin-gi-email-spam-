import pandas as pd
import random

# Danh sách các mẫu email spam cơ bản
spam_templates = [
    """great {job_type} job opportunity! place our {product} in stores and earn ${amount} per placement. call {phone} to get started! to remove, email {email} with subject 'remove'.""",
    """save on {service}! get {discount}% off with our exclusive offer. send ${cash} to {address} for details. hurry, limited time!""",
    """email {num} million people for ${price}! buy our {num}M email list on CD. make ${profit} with just 0.1% response. order at {phone} or send to {address}.""",
    """adults only! watch {video_content} for only ${price}! order now at {phone} or send to {address}. remove by emailing {email} with subject 'remove'.""",
    """avoid taxes legally! learn how for only ${price}. send to {address} or call {phone}. guaranteed to save you thousands! email {email} to unsubscribe.""",
    """make ${profit} fast! invest in our {investment} for huge returns. call {phone} or visit {url} to start today!""",
    """exclusive offer! get {product} for only ${price}. contact {phone} or email {email} for details. act now!""",
    """join our {program} and earn ${amount} weekly! no experience needed. call {phone} or send to {address}.""",
    """limited time! {service} at {discount}% off. visit {url} or call {phone} to claim your deal!""",
    """get rich quick! our {product} guarantees ${profit}. order now at {phone} or {address}.""",
    # Mới: Các mẫu đa dạng hơn
    """lose {weight} pounds in {duration}! try our {product} for only ${price}. order at {url} or call {phone}. limited stock!""",
    """win a {prize}! enter our {event} for a chance to win. click {url} or call {phone} now! unsubscribe at {email}.""",
    """boost your {skill} with our {program}! only ${price} for lifetime access. contact {phone} or visit {url}.""",
    """travel to {destination} for only ${price}! book now at {url} or call {phone}. exclusive deal ends soon!""",
    """protect your {asset} with our {service}! get {discount}% off today. send ${cash} to {address} or call {phone}.""",
    """earn ${amount} daily from home! join our {program} and start today. visit {url} or email {email}.""",
    """free trial! try our {product} for {duration}. order now at {phone} or {url}. don’t miss out!""",
    """double your {investment_type} in {duration}! invest ${price} today. call {phone} or visit {url}.""",
    """get {product} for free! just pay ${cash} shipping. order at {phone} or send to {address}.""",
    """urgent! claim your ${profit} prize now! click {url} or call {phone}. limited time offer!"""
]

job_types = ["part-time", "summer", "weekend", "home-based", "freelance", "remote", "seasonal", "flexible", "online", "temporary"]
products = ["display boxes", "credit applications", "marketing kits", "promo cards", "health supplements", "e-books", "gift cards", "software licenses", "discount vouchers", "training manuals"]
services = ["auto insurance", "home loans", "internet service", "software tools", "health insurance", "travel packages", "legal advice", "web hosting", "security systems", "online courses"]
video_contents = ["world record videos", "exclusive adult content", "celebrity tapes", "special events", "training videos", "motivational seminars", "live concerts", "exclusive interviews"]
investments = ["stock trading system", "crypto plan", "real estate deal", "business opportunity", "forex trading", "retirement fund", "startup shares", "gold investment"]
programs = ["affiliate program", "marketing team", "sales network", "online business", "referral program", "franchise opportunity", "mentorship program", "dropshipping network"]
amounts = ["10", "20", "50", "100", "200", "500", "1000", "2500"]
prices = ["9.95", "19.99", "49", "99", "199", "29.99", "79", "149", "299", "499"]
discounts = ["50", "70", "80", "90", "60", "75", "85", "95"]
profits = ["1000", "5000", "10000", "100000", "50000", "250000", "1000000", "2000"]
phones = ["1-800-123-4567", "1-888-987-6543", "1-877-555-1234", "1-866-789-0123", "1-800-555-6789", "1-844-321-0987", "1-855-456-1234", "1-888-777-2222"]
emails = ["info123@hotmail.com", "sales456@yahoo.com", "contact789@juno.com", "offer101@gmail.com", "promo202@outlook.com", "deals303@aol.com", "support404@yahoo.com", "info505@gmail.com"]
addresses = ["PO Box 123, New York, NY 10001", "456 Main St, Los Angeles, CA 90001", "789 Oak St, Chicago, IL 60601", "321 Pine St, Miami, FL 33101", "654 Elm St, Houston, TX 77001", "987 Maple Ave, Seattle, WA 98101", "147 Cedar Rd, Atlanta, GA 30301", "258 Birch Ln, Boston, MA 02101"]
urls = ["http://offer123.com", "http://deals456.biz", "http://promo789.net", "http://sale101.org", "http://getrich202.com", "http://winbig303.biz", "http://shop404.net", "http://deal505.org"]
# Thêm các danh sách mới cho các placeholder mới
weights = ["10", "20", "30", "50"]
durations = ["1 week", "2 weeks", "30 days", "1 month", "10 days"]
prizes = ["free vacation", "$1000 cash", "new iPhone", "luxury car"]
events = ["online contest", "lucky draw", "sweepstakes", "giveaway"]
skills = ["coding skills", "marketing skills", "business acumen", "language proficiency"]
destinations = ["Hawaii", "Paris", "Tokyo", "Las Vegas"]
assets = ["home", "car", "savings", "business"]
investment_types = ["savings", "portfolio", "income", "wealth"]

# Tạo 100 email spam
data = {'emails': [], 'labels': []}
for i in range(100):
    template = random.choice(spam_templates)
    email_content = template.format(
    job_type=random.choice(job_types),
    product=random.choice(products),
    service=random.choice(services),
    video_content=random.choice(video_contents),
    investment=random.choice(investments),
    program=random.choice(programs),
    amount=random.choice(amounts),
    price=random.choice(prices),
    discount=random.choice(discounts),
    profit=random.choice(profits),
    phone=random.choice(phones),
    email=random.choice(emails),
    address=random.choice(addresses),
    url=random.choice(urls),
    num=random.randint(1, 100),
    cash=random.randint(50, 500),            # dành cho {cash}
    weight=random.choice(weights),           # dành cho {weight}
    duration=random.choice(durations),       # dành cho {duration}
    prize=random.choice(prizes),             # dành cho {prize}
    event=random.choice(events),             # dành cho {event}
    skill=random.choice(skills),             # dành cho {skill}
    destination=random.choice(destinations), # dành cho {destination}
    asset=random.choice(assets),             # dành cho {asset}
    investment_type=random.choice(investment_types) # dành cho {investment_type}
)
    data['emails'].append(email_content)
    data['labels'].append(1)

# Tạo DataFrame
df = pd.DataFrame(data)

# Lưu vào file CSV
output_path = 'D:/hocAITuDau/du_an_llm_classfication_229/phan_loai_spam_bayes/sample_spam_emails_100.csv'
df.to_csv(output_path, index=False, encoding='utf-8')

# Kiểm tra dữ liệu
print("Dữ liệu đã lưu vào:", output_path)
print("\nNội dung DataFrame (5 dòng đầu):")
print(df.head())

# Kiểm tra file đã lưu
df_read = pd.read_csv(output_path)
print("\nKiểm tra file CSV đã đọc (5 dòng đầu):")
print(df_read.head())