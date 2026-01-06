from flask import Flask, jsonify
from flask_cors import CORS
app = Flask(__name__)
CORS(app)
@app.route('/')
def home():
    data =[
    {
        "message": "Hello, World!",
        "status": "success"
    },
    {
        "message": "Bonjour tout le monde!",
        "status": "success"
    },
    ]
    return jsonify(data)
    

if __name__ == '__main__':
    app.run(debug=True)
