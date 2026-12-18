from flask import Flask, jsonify, render_template, request
import pickle
import os


app = Flask(__name__)
app.config["DEBUG"] = True

os.chdir(os.path.dirname(__file__))

# End Point "/"
@app.route('/', methods=['GET'])
def home():
    return "<h1>Nuestra API</h1><p>Ésta es una API para practicar en clase.</p>"
    # return render_template('index.html', mensaje_exito=None)


@app.route('/v1/predict', methods=['GET'])
def predict():
    model = pickle.load(open('ad_model.pkl','rb'))
    tv = request.args.get('tv', None)
    radio = request.args.get('radio', None)
    newspaper = request.args.get('newspaper', None)

    print(tv,radio,newspaper)
    print(type(tv))

    if tv is None or radio is None or newspaper is None:
        return "Args empty, the data are not enough to predict"
    else:
        prediction = model.predict([[float(tv),float(radio),float(newspaper)]])
    # [[float(tv),float(radio),float(newspaper)]]
    # [pred1]
    return jsonify({'predictions': prediction[0]})


app.run()