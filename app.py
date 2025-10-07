from flask import Flask, render_template, request
import pickle, os

app = Flask(__name__)

# Load model and vectorizer
model = pickle.load(open('model.pkl', 'rb'))
vectorizer = pickle.load(open('vectorizer.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    text = request.form.get('text', '')
    # basic cleaning: lowercase
    cleaned = text.lower().strip()
    X = vectorizer.transform([cleaned])
    pred = model.predict(X)[0]
    sentiment = "😊 Positive" if pred == 1 else "☹️ Negative"
    color = "green" if pred == 1 else "red"
    return render_template('index.html', prediction=sentiment, color=color, text=text)

if __name__ == '__main__':
    app.run(debug=True)
