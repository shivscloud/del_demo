from flask import Flask, jsonify
app = Flask(__name__)

@app.route('/')
def home():
    return """
      <h1>welcome to github action deployment</h1>
      <h2>python sample application deployment with CICD</h2>
    """
@app.route('/health')
def health():
    return jsonify({
        "status": "UP",
        "application": "python-app"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)



      


