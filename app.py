from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    # Handle prediction logic here
    # Retrieve image and audio files from request
    # Process files, predict age using your deep learning model
    # Dummy response for demonstration
    predicted_age = 30  # Replace with actual prediction logic

    # Return prediction result as JSON
    return jsonify({'age': predicted_age})

if __name__ == '__main__':
    app.run(debug=True)
