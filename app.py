from flask import Flask, render_template, request, redirect, session
import pickle
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"

model = pickle.load(open('model/fake_news_model.pkl','rb'))
vectorizer = pickle.load(open('model/tfidf_vectorizer.pkl','rb'))

@app.route('/', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        user = request.form['username']
        pwd = request.form['password']

        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE username=? AND password=?", (user,pwd))
        result = c.fetchone()

        if result:
            session['user'] = user
            return redirect('/home')
        else:
            return "Invalid Login"

    return render_template('login.html')

@app.route('/home')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    news = request.form['news']

    vect = vectorizer.transform([news])
    pred = model.predict(vect)[0]
    prob = model.predict_proba(vect)[0]

    confidence = max(prob)*100

    result = "Real News ✅" if pred==1 else "Fake News ❌"

    return render_template('index.html',
                           prediction_text=result,
                           confidence=round(confidence,2))

@app.route('/dashboard')
def dashboard():
    fake = 10
    real = 20
    return render_template('dashboard.html', fake=fake, real=real)

if __name__ == "__main__":
    app.run(debug=True)