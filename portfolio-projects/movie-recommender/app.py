from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
def recommend(movies,title,k=3):
    titles=[m["title"] for m in movies]
    i=titles.index(title)
    x=TfidfVectorizer().fit_transform([m["genres"] for m in movies])
    scores=cosine_similarity(x[i],x)[0]
    return [titles[j] for j in sorted(range(len(titles)),key=lambda j:-scores[j]) if j!=i][:k]
if __name__=="__main__":
    movies=[{"title":"Orbit","genres":"science fiction space"},{"title":"Mars","genres":"science fiction space"},{"title":"Garden","genres":"romance drama"}]
    print(recommend(movies,"Orbit"))
