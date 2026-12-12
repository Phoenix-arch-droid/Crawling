from flask import Flask, request, jsonify

app = Flask(__name__)

veggies_db = {
    1: {'name': 'Tomato', 'quantity': '1 kg', 'price': 20},
    2: {'name': 'Potato', 'quantity': '1 kg', 'price': 10},
    3: {'name': 'Carrot', 'quantity': '1 kg', 'price': 60}
}

@app.route('/')
def index():
    return '<h1>Welcome to Farm</h1>'

@app.route('/veggies', methods=['GET'])
def veggies():
    if veggies_db:
        return jsonify(veggies_db), 200
    else:
        return jsonify({'Error': 'No Data Found'}), 404

@app.route('/veggies/<id>', methods=['GET'])


def veggie(id):
    id = int(id)
    if veggies_db.get(id):
        return jsonify(veggies_db.get(id)), 200
    else:
        return jsonify({'Error': 'No Veggie Found'}), 404


def generate_id():
    if veggies_db:
        new_id = max(veggies_db.keys()) + 1
    else :
        new_id = 1
    return new_id

@app.route('/add_veggie', methods=['POST'])


def add_veggie():
    data = request.get_json()
    if not data or not data.get('name') or not data.get('quantity') or not data.get('price'):
        return jsonify({'Error': 'Bad Request'}), 404
    else :
        id = generate_id()
        veggies_db[id] = {'name': data.get('name'), 'quantity': data.get('quantity'),'price': data.get('price')}
        return jsonify(veggies_db[id]), 201














if __name__ == '__main__':
    app.run(debug=True)

