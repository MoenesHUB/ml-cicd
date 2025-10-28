from flash import Flask,request,jsonify
import numpy as np 
app = Flask(__name__)
@app.route('/')
def home():
return "ML CI/CD Demo is running!"
@app.route('/predict',methods=['POST'])
def predict():
 data = request.get_json()
 prediction = np.mean(["values"]) 
 return jsonify({"prediction": prediction})
 
 
 
 
if __name__=="__name__":
app.run(host='0.0.0.0', port=5000

