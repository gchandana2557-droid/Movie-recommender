from flask import Flask, render_template, request, session
import pandas as pd

app = Flask(__name__)
app.secret_key = "movieproject"

movies = pd.read_csv("movies.csv")

@app.route('/')
def home():
    return render_template('name.html')

@app.route('/language', methods=['POST'])
def language():
    session['name'] = request.form['name']
    return render_template('language.html')

@app.route('/genre', methods=['POST'])
def genre():
    session['language'] = request.form['language']
    return render_template('genre.html')

@app.route('/rating', methods=['POST'])
def rating():
    session['genre'] = request.form['genre']
    return render_template('rating.html')

@app.route('/result', methods=['POST'])
def result():

    min_rating = float(request.form['min_rating'])
    max_rating = float(request.form['max_rating'])

    filtered = movies[
        (movies['Language'] == session['language']) &
        (movies['Genre'] == session['genre']) &
        (movies['Rating'] >= min_rating) &
        (movies['Rating'] <= max_rating)
    ]

    movie_list = filtered[['Movie', 'Rating']].values.tolist()

    return render_template(
        'result.html',
        movies=movie_list,
        name=session['name']
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)