import pandas as pd
import re
import os
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report
import joblib

# Khởi tạo lemmatizer và stopwords
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

# File CSV
file_path = r'D:/hocAITuDau/du_an_llm_classfication_229/phan_loai_spam_bayes/merged_spam_clean.csv'

# Đọc dữ liệu
df = pd.read_csv(file_path, encoding='latin1')

# Kiểm tra dữ liệu
print("Dữ liệu ban đầu:")
print(df.head())
print("\nSố lượng null:")
print(df.isnull().sum())

# Xử lý null
df['emails'].fillna('', inplace=True)
df['labels'] = df['labels'].astype(int)

# Hàm làm sạch text
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', '', text)
    text = ' '.join(text.split())
    words = []
    for word in text.split():
        if word not in stop_words:
            if word.isdigit():
                words.append(word)
            else:
                words.append(lemmatizer.lemmatize(word))
    return ' '.join(words)

# Áp dụng clean text
df['emails_clean'] = df['emails'].apply(clean_text)

# Đường dẫn lưu model
model_path = 'naive_bayes_spam_model.pkl'
vectorizer_path = 'tfidf_vectorizer.pkl'

# Hỏi user có load model không
if os.path.exists(model_path) and os.path.exists(vectorizer_path):
    choice = input("Model và vectorizer đã tồn tại. Bạn có muốn load lại model không? (y/n): ").strip().lower()
else:
    choice = 'n'  # Nếu chưa có file, phải train

if choice == 'y':
    # Load model và vectorizer
    model = joblib.load(model_path)
    vectorizer = joblib.load(vectorizer_path)
    print("Đã load model và vectorizer thành công!")
else:
    # Chuyển text thành ma trận TF-IDF
    vectorizer = TfidfVectorizer(max_features=5000)
    X = vectorizer.fit_transform(df['emails_clean'])
    y = df['labels']

    # Chia train-test
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train Naive Bayes
    model = MultinomialNB()
    model.fit(X_train, y_train)

    # Dự đoán và đánh giá
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"\nAccuracy: {accuracy:.2f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))

    # Lưu model và vectorizer
    joblib.dump(model, model_path)
    joblib.dump(vectorizer, vectorizer_path)
    print("Đã train xong và lưu model + vectorizer!")

# Dự đoán email mẫu
sample_email = """great part-time job! earn $10 per box placed in stores.i will help you to do the work"""
sample_clean = clean_text(sample_email)
sample_vec = vectorizer.transform([sample_clean])
prediction = model.predict(sample_vec)
print(f"\nDự đoán cho email mẫu: {'Spam' if prediction[0] == 1 else 'Không phải spam'}")
