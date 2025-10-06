from flask import Flask, render_template, request, jsonify
import pandas as pd

app = Flask(__name__)

@app.route('/')
def index():
    # Read tab-separated data
    df = pd.read_csv('test_data.txt', sep='\s+', engine='python')
    data = {
        'x': df['x'].tolist(),
        'y': df['y'].tolist()
    }
    return render_template('index.html', data=data)

@app.route('/click', methods=['POST'])
def click():
    point = request.json
    print(f"Clicked point: {point}")  # You can save this to a file or DB
    return jsonify({'status': 'success'})

if __name__ == '__main__':
    app.run(debug=True)