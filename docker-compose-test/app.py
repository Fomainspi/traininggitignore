from flask import Flask
import redis

app = Flask(__name__)
r = redis.Redis(host='redis', port=6379)

@app.route('/')
def index():
    count = r.incr('visits')
    return f"Will Foma on his way to Devops Engineer. This page has been visited {count} times."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

