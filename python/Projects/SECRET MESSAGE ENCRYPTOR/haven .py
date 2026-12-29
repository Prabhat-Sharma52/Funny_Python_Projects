from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

heaven_high_score = 0

@app.route('/')
def index():
    return render_template('index.html', high_score=heaven_high_score)

@app.route('/save_score', methods=['POST'])
def save_score():
    global heaven_high_score
    data = request.get_json()
    score = data.get('score', 0)
    
    if score > heaven_high_score:
        heaven_high_score = score
        
    return jsonify({'high_score': heaven_high_score})

if __name__ == '__main__':
    app.run(debug=True)
