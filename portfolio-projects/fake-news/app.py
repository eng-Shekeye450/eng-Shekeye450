from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
def train(texts, labels):
    return make_pipeline(TfidfVectorizer(ngram_range=(1,2)), LogisticRegression()).fit(texts,labels)
if __name__ == "__main__":
    import csv,sys
    with open(sys.argv[1],encoding="utf-8") as f: rows=list(csv.DictReader(f))
    model=train([r["text"] for r in rows],[r["label"] for r in rows])
    print(model.predict([sys.argv[2]])[0])
