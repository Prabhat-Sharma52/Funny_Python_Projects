from Flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Server memory mein high score store karne ke liye
high_score = 0

@app.route('/')
def index():
    return render_template('index.html', high_score=high_score)

@app.route('/save_score', methods=['POST'])
def save_score():
    global high_score
    data = request.get_json()
    score = data.get('score', 0)
    
    if score > high_score:
        high_score = score
        
    return jsonify({'high_score': high_score})

if __name__ == '__main__':
    app.run(debug=True)
