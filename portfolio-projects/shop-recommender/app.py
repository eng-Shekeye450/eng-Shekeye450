from flask import Flask,render_template_string,request
app=Flask(__name__)
PRODUCTS=[("Laptop","electronics",600),("Mouse","electronics",20),("Keyboard","electronics",40),("Notebook","stationery",5),("Pen","stationery",2)]
def recommend(name):
    selected=next((p for p in PRODUCTS if p[0]==name),None)
    return [p for p in PRODUCTS if selected and p[1]==selected[1] and p!=selected]
@app.get("/")
def home():
    name=request.args.get("product","")
    return render_template_string("""<h1>Product catalog</h1><ul>{% for p in products %}<li><a href="{{ url_for('home',product=p[0]) }}">{{p[0]}}</a> — ${{p[2]}}</li>{% endfor %}</ul><h2>Related products</h2><ul>{% for p in related %}<li>{{p[0]}}</li>{% endfor %}</ul>""",products=PRODUCTS,related=recommend(name))
if __name__=="__main__": app.run()
