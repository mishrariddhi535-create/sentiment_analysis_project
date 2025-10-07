# Sentiment Analysis Flask App

Simple Flask web app that predicts sentiment (Positive / Negative) for short text.
This project includes a tiny pre-trained model (trained on a few examples) for demo purposes.

## Run locally

1. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate    # mac / linux
   venv\Scripts\activate     # windows
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the app:
   ```bash
   python app.py
   ```

4. Open your browser at `http://127.0.0.1:5000`

## Notes
- This demo model is small and for educational purposes only. Replace `model.pkl` and `vectorizer.pkl` with your own trained files for production.
