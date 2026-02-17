from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/divide')
def divide():
    try:
        a = float(request.args.get('a'))
        b = float(request.args.get('b'))

        if b == 0:
            return jsonify({"error": "Division by zero is not allowed"}), 400

        return jsonify({"result": a / b})

    except (TypeError, ValueError):
        return jsonify({"error": "Invalid input. Provide numbers a and b"}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
