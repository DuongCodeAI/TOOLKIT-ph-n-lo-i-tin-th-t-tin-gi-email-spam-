import pandas as pd
import re
import nltk
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import joblib
import os

# nltk.download('stopwords')
# nltk.download('wordnet')

DATA_PATH = r"D:\hocAITuDau\du_an_llm_classfication_229\evaluation.csv"
MODEL_PATH = "phan_loai_email/logreg_model.pkl"
VECTORIZER_PATH = "phan_loai_email/tfidf_vectorizer.pkl"

stop_words = set(stopwords.words('english'))      # bo cac tu ko co nghia (ta, is, the, ...)
lemmatizer = WordNetLemmatizer()                  # chuyen ve dang goc (running -> run, better -> good, ...)

def clean_text(text):      # ham tien xu ly text du lieu dau vao 
    text = str(text).lower()
    text = re.sub(r"[^a-z\s]", "", text)        # loai bo ky tu dac biet, chi giu lai chu cai va khoang trang
    tokens = text.split()               # tach thanh cac tu bang cach cat theo khoang trang
    tokens = [lemmatizer.lemmatize(token) for token in tokens if token not in stop_words] # bo stopwords va lemmatize, chuyen ve dang goc
    return " ".join(tokens)

# ------------------- KIỂM TRA MODEL -------------------
if os.path.exists(MODEL_PATH) and os.path.exists(VECTORIZER_PATH):
    print("✅ Đã tìm thấy model, load từ file...")
    clf = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)

else:
    print("⚠️ Chưa có model, tiến hành train mới...")
    df = pd.read_csv(DATA_PATH)

    print("Unique values in label:", df["label"].unique()[:20])

# Giữ lại chỉ những dòng label = 0 hoặc 1
    df = df[df["label"].isin([0, 1, "0", "1"])]
    
    # Chuyển label về int
    df["label"] = df["label"].astype(int)
    
    print("Cleaned labels:", df["label"].unique())
    print("Số dòng sau khi clean:", len(df))

    df = df[['text', 'label']].dropna()
    df['cleaned_text'] = df['text'].apply(clean_text)

    X_train, X_test, y_train, y_test = train_test_split(   # chia du lieu la train va test, test chiem 20% va o du lieu y_test thi random nhan 
        df['cleaned_text'], df['label'], test_size=0.2, random_state=42
    )

    vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1, 2)) # chuyen toi da 5000 tu thanh vecor so, 1 hoac 2 tu lien tiep nhau 
    x_train_vec = vectorizer.fit_transform(X_train)      # them trong so cho vector so
    x_test_vec = vectorizer.transform(X_test)    #bien tat ca thanh ma tran 

    clf = LogisticRegression(max_iter=1000)

    clf.fit(x_train_vec, y_train)

    y_pred = clf.predict(x_test_vec)
    print(classification_report(y_test, y_pred))
    print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
    print("Classification Accuracy:", accuracy_score(y_test, y_pred))

    joblib.dump(clf, MODEL_PATH)
    joblib.dump(vectorizer, VECTORIZER_PATH)
    print("💾 Model & vectorizer đã được lưu.")

# ------------------- DỰ ĐOÁN INPUT MỚI -------------------
new_text = "HAVANA (Reuters) - President Barack Obama on Tuesday called for nations around the world to unite to defeat terrorism, saying the thoughts and prayers of Americans were with Belgium after the attacks in Brussels that killed 34 people. �We must be together regardless of nationality or race or faith in fighting against the scourge of terrorism,� Obama told Cubans during a historic visit to Havana"
cleaned_new_text = clean_text(new_text)
new_vec = vectorizer.transform([cleaned_new_text])

prediction = clf.predict(new_vec)
proba = clf.predict_proba(new_vec)

print("\n🔮 Dự đoán input mới:")
print("Input:", new_text)
print("Cleaned:", cleaned_new_text)
print("Prediction (0=Fake, 1=Real):", prediction[0])
print("Confidence (Fake vs Real):", proba[0])
