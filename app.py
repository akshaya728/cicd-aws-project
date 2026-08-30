from flask import Flask, jsonify
import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>Akshaya DevOps Portfolio App</h1><p>CI/CD Piprline running on AWs EC2 + Docker</p>'

@app.route('/status')
def status():
    return jsonfy({
         "status": "healthy",
         "timestamp": str(datatime.datatime.now()),
         "version": "1.0.0"
    })

@app.route('/about')
def about():
    return jsonfy({
       "projects": "Containerized CI/CD App",
       "stack": ["Flask", "Docker", "GitHub Actions", "AWS EC2"],
       "author": "Akshaya"
})

if __name__== '__main__':
    app.run(host='0.0.0.0', port=5000)
