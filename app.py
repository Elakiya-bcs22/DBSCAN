from flask import Flask, render_template, request
import numpy as np
import pickle

app = Flask(__name__)

# Load saved model and scaler
model = pickle.load(open('model.pkl', 'rb'))
scaler = pickle.load(open('scaler.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    speed = float(request.form['speed'])
    volume = float(request.form['volume'])

    input_data = np.array([[speed, volume]])
    input_scaled = scaler.transform(input_data)

    # Predict using fitted DBSCAN (we use fit_predict manually because DBSCAN doesn't have `.predict`)
    all_data = np.vstack([model.components_ if hasattr(model, 'components_') else input_scaled, input_scaled])
    from sklearn.cluster import DBSCAN
    temp_model = DBSCAN(eps=model.eps, min_samples=model.min_samples).fit(all_data)
    label = temp_model.labels_[-1]

    result = "Anomaly" if label == -1 else f"Cluster {label}"
    return render_template('index.html', prediction=f"Traffic Point is: {result}")

if __name__ == '__main__':
    app.run(debug=True)
