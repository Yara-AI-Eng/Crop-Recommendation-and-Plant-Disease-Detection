from flask import Flask, render_template, request, send_from_directory, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin, LoginManager, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
import cv2
import pickle
import joblib
import numpy as np
from sklearn.svm import SVC
from keras.models import load_model
import pandas as pd
import os

#load model
model_corn =load_model("AG_Corn_Plant_VGG19 .h5")
model_cotton =load_model("AG_COTTON_plant_VGG19.h5")
model_grape= load_model("AI_Grape.h5")
model_potato= load_model("AI_Potato_VGG19.h5")
model_tomato= load_model("AI_Tomato_model_inception.h5")

disease_info = pd.read_csv('disease_info.csv' , encoding='cp1252')
supplement_info = pd.read_csv('supplement_info.csv',encoding='cp1252')
COUNT = 0
app = Flask(__name__)

app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 1
app.config['SQLALCHEMY_DATABASE_URI'] = (
    'mssql+pyodbc://localhost/PlantDB?driver=ODBC+Driver+17+for+SQL+Server;'
    'trusted_connection=yes;'
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = os.environ.get('SECRET_KEY') or os.urandom(24).hex()

# Initialize SQLAlchemy and LoginManager
db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

# User model for the database (updated to match the new 'users' table structure)
class User(UserMixin, db.Model):
    __tablename__ = 'users'

    user_id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False, unique=True)
    email = db.Column(db.String(255), nullable=False, unique=True)
    password = db.Column(db.String(255), nullable=False)
    plan_id = db.Column(db.Integer, nullable=False)
    usage = db.Column(db.Integer, nullable=False, default=0)

    def get_id(self):
        return str(self.user_id)

# Plan model for the database (unchanged)
class Plan(db.Model):
    __tablename__ = 'plans'
    plan_id = db.Column(db.Integer, primary_key=True)
    plan_name = db.Column(db.String(50), unique=True, nullable=False)
    max_usage = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Numeric(10, 2), nullable=False)

# Initialize the database with the existing database schema
with app.app_context():
    db.create_all()

# User loader function for Flask-Login
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Login route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # Retrieve the user by username
        user = User.query.filter_by(username=username).first()
        print(user)
        # Check if the user exists and compare the plaintext password
        if user and check_password_hash(user.password, password):  # Compare plaintext passwords directly
            login_user(user)
            return redirect(url_for('custom_dashboard'))
        else:
            flash("Invalid credentials. Please try again.")
    
    return render_template('login.html')

@app.route('/', methods=['GET', 'POST'])
def login2():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # Retrieve the user by username
        user = User.query.filter_by(username=username).first()
        print(user)
        # Check if the user exists and compare the plaintext password
        if user and check_password_hash(user.password, password):  # Compare plaintext passwords directly
            login_user(user)
            return redirect(url_for('custom_dashboard'))
        else:
            flash("Invalid credentials. Please try again.")
    
    return render_template('login.html')


# Subscription page
@app.route('/subscribe', methods=['GET', 'POST'])
def subscribe():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        plan_id = request.form['plan']  # Get the selected plan ID
        
        # Check if the username already exists
        if User.query.filter_by(username=username).first():
            flash('Username already exists. Please choose a different one.')
        elif User.query.filter_by(email=email).first():
            flash('Email already registered. Please choose a different one.')
        else:
            # Check if the selected plan_id exists in the plans table
            plan = Plan.query.filter_by(plan_id=plan_id).first()
            if not plan:
                flash('Invalid plan selected. Please choose a valid plan.')
                return redirect(url_for('subscribe'))
            
            # Create new user with plain text password and save to the database
            new_user = User(username=username, email=email, password=generate_password_hash(password), plan_id=plan_id)
            db.session.add(new_user)
            db.session.commit()
            flash('Account created successfully! Please log in.')
            return redirect(url_for('login'))
    
    # Fetch available plans for the subscription page
    plans = Plan.query.all()
    return render_template('subscribe.html', plans=plans)



@app.route('/dashboard', endpoint='custom_dashboard')
def home():
    
      

    return render_template('index.html',supplement_image = list(supplement_info['supplement image']),
                           supplement_name = list(supplement_info['supplement name']), disease = list(disease_info['disease_name']), buy = list(supplement_info['buy link']))

@app.route('/leaf_detection')
def leaf_detection():
    return render_template('leaf_detection.html')

@app.route('/inputcotton')
def inputcotton():
    return render_template('prediction_cotton.html')

@app.route('/market', methods=['GET', 'POST'])
def market():
    return render_template('market.html', supplement_image = list(supplement_info['supplement image']),
                           supplement_name = list(supplement_info['supplement name']), disease = list(disease_info['disease_name']), buy = list(supplement_info['buy link']))

@app.route('/inputcorn')
def inputcorn():
    return render_template('prediction_Corn.html')

@app.route('/inputgrape')
def inputgrape():
    return render_template('prediction_Grape.html')

@app.route('/inputpotato')
def inputpotato():
    return render_template('prediction_potato.html')

@app.route('/inputtomato')
def inputtomato():
    return render_template('prediction_tomato.html')

@app.route('/input_crop_recommendation')
def input_crop_recommendation():
    return render_template('crop_recomdation.html')



@app.route('/data' , methods = ['POST','GET'])
def submit():
    if request.method == 'POST':
        name = request.form['name']
        phone = int(request.form['phone'])
        email = request.form['email']
        subject =request.form['subject']
        message =request.form['message']

        print("Name Of User:",name)
        print("Phone no:",phone)
        print("Email:",email)
        print("subject:",subject)
        print("message:",message)

        return render_template('index.html')
    
    else :
        return render_template('index.html')


@app.route('/predictioncotton',methods = ['POST'])
def predictioncotton():
    global COUNT
    img = request.files['image']

    img.save('static/img/{}.jpg'.format(COUNT))
    img_arr = cv2.imread('static/img/{}.jpg'.format(COUNT))

    img_arr = cv2.resize(img_arr, (224, 224))
    img_arr = img_arr / 255.0
    img_arr = img_arr.reshape(1, 224, 224, 3)
    predictions = model_cotton.predict(img_arr)
    prediction=np.argmax(predictions, axis=1)
    print(prediction[0])
    #
    # x = round(prediction[0])
    # # y = round(prediction[0, 1], 2)
    # preds = np.array([x])
    COUNT += 1
    if prediction[0] == 0:
        # cv2.imwrite('static/images/{}.jpg'.format(COUNT), img)
        return render_template('Output.html', data=["diseased cotton leaf", 'green'])
    elif prediction[0] == 1:
        # cv2.imwrite('static/images/{}.jpg'.format(COUNT), img)
        return render_template('Output.html', data=["diseased cotton plant", 'red'])
    elif prediction[0] == 2:
        # cv2.imwrite('static/images/{}.jpg'.format(COUNT), img)
        return render_template('Output.html', data=["fresh cotton leaf", 'red'])
    else:
        # cv2.imwrite('static/images/{}.jpg'.format(COUNT), img)
        return render_template('Output.html', data=["fresh cotton plant", 'red'])


@app.route('/predictioncorn', methods=['POST'])
def predictioncorn():
    global COUNT
    img = request.files['image']

    img.save('static/img/{}.jpg'.format(COUNT))
    img_arr = cv2.imread('static/img/{}.jpg'.format(COUNT))

    img_arr = cv2.resize(img_arr, (224, 224))
    img_arr = img_arr / 255.0
    img_arr = img_arr.reshape(1, 224, 224, 3)
    predictions = model_corn.predict(img_arr)
    prediction = np.argmax(predictions, axis=1)
    print(prediction[0])

    COUNT += 1
    if prediction[0] == 0:
        return render_template('Output.html', data=["Blight"])
    elif prediction[0] == 1:
        return render_template('Output.html', data=["Common_Rust"])
    elif prediction[0] == 2:
        return render_template('Output.html', data=["Gray_Leaf_Spot"])
    else:
        return render_template('Output.html', data=["Healthy"])



@app.route('/predictiongrape',methods = ['POST'])
def predictiongrape():
    global COUNT
    img = request.files['image']

    img.save('static/img/{}.jpg'.format(COUNT))
    img_arr = cv2.imread('static/img/{}.jpg'.format(COUNT))

    img_arr = cv2.resize(img_arr, (224, 224))
    img_arr = img_arr / 255.0
    img_arr = img_arr.reshape(1, 224, 224, 3)
    predictions = model_grape.predict(img_arr)
    prediction=np.argmax(predictions, axis=1)
    print(prediction[0])
    #
    # x = round(prediction[0])
    # # y = round(prediction[0, 1], 2)
    # preds = np.array([x])
    COUNT += 1
    if prediction[0] == 0:
        # cv2.imwrite('static/images/{}.jpg'.format(COUNT), img)
        return render_template('Output.html', data=["Grape___Black_rot'", 'green'])
    elif prediction[0] == 1:
        # cv2.imwrite('static/images/{}.jpg'.format(COUNT), img)
        return render_template('Output.html', data=["Grape___Esca_(Black_Measles)", 'red'])
    elif prediction[0] == 2:
        # cv2.imwrite('static/images/{}.jpg'.format(COUNT), img)
        return render_template('Output.html', data=["Grape___Leaf_blight_(Isariopsis_Leaf_Spot)", 'red'])
    else:
        # cv2.imwrite('static/images/{}.jpg'.format(COUNT), img)
        return render_template('Output.html', data=["Grape___healthy", 'red'])






@app.route('/predictionpotato',methods = ['POST'])
def predictionpotato():
    global COUNT
    img = request.files['image']

    img.save('static/img/{}.jpg'.format(COUNT))
    img_arr = cv2.imread('static/img/{}.jpg'.format(COUNT))

    img_arr = cv2.resize(img_arr, (224, 224))
    img_arr = img_arr / 255.0
    img_arr = img_arr.reshape(1, 224, 224, 3)
    predictions = model_potato.predict(img_arr)
    prediction=np.argmax(predictions, axis=1)
    print(prediction[0])
    #
    # x = round(prediction[0])
    # # y = round(prediction[0, 1], 2)
    # preds = np.array([x])
    COUNT += 1
    if prediction[0] == 0:

        return render_template('Output.html', data=["Potato_Early_blight", 'red'])
    elif prediction[0] == 1:
        # cv2.imwrite('static/images/{}.jpg'.format(COUNT), img)
        return render_template('Output.html', data=["Potato_Late_blight", 'red'])

    else:
        # cv2.imwrite('static/images/{}.jpg'.format(COUNT), img)
        return render_template('Output.html', data=["Potato_healthy ", 'red'])




@app.route('/predictiontomato', methods=['POST'])
def predictiontomato():
    global COUNT
    img = request.files['image']

    img.save('static/img/{}.jpg'.format(COUNT))
    img_arr = cv2.imread('static/img/{}.jpg'.format(COUNT))

    img_arr = cv2.resize(img_arr, (224, 224))
    img_arr = img_arr / 255.0
    img_arr = img_arr.reshape(1, 224, 224, 3)
    predictions = model_tomato.predict(img_arr)
    prediction = np.argmax(predictions, axis=1)
    print(prediction[0])

    COUNT += 1
    if prediction[0] == 0:
        return render_template('Output.html', data=["Bacterial_spot"])
    elif prediction[0] == 1:
        return render_template('Output.html', data=["Early_blight"])
    elif prediction[0] == 2:
        return render_template('Output.html', data=["Late_blight"])
    elif prediction[0] == 3:
        return render_template('Output.html', data=["Leaf_Mold"])
    elif prediction[0] == 4:
        return render_template('Output.html', data=["Septoria_leaf_spot"])
    elif prediction[0] == 5:
        return render_template('Output.html', data=["Spider_mites Two-spotted_spider_mite"])
    elif prediction[0] == 6:
        return render_template('Output.html', data=["Target_Spot"])
    elif prediction[0] == 7:
        return render_template('Output.html', data=["Tomato_Yellow_Leaf_Curl_Virus"])
    elif prediction[0] == 8:
        return render_template('Output.html', data=["Tomato_mosaic_virus"])
    else:
        return render_template('Output.html', data=["Healthy"])



@app.route('/crop_recommendation' , methods = ['POST','GET'])
def crop_recommendation():
    if request.method == 'POST':
        Nitrogen = float(request.form['Nitrogen'])
        Phosphorus = float(request.form['Phosphorus'])
        Potassium = float(request.form['Potassium'])
        temperature =float(request.form['temperature'])
        humidity =float(request.form['humidity'])
        rainfall =float(request.form['rainfall'])
        ph =float(request.form['ph'])
        # State =request.form['State']
        print(Nitrogen,Phosphorus,Potassium,temperature,humidity,rainfall,ph)

        # Load the Model back from file
        with open("Crop_Recomandation_RF.pkl", 'rb') as file:
            Pickled_RF_Model = pickle.load(file)
            print(Pickled_RF_Model)
        result = Pickled_RF_Model.predict([[Nitrogen,Phosphorus,Potassium,temperature,humidity,ph,rainfall]])
        print(result)
        if result[0] == 20:
            return render_template('crop_recomdation.html', data=["rice",'green'])
        elif result[0] == 11:
            return render_template('crop_recomdation.html', data=["maize",'green'])
        elif result[0] == 3:
            return render_template('crop_recomdation.html', data=["chickpea",'green'])
        elif result[0] == 9:
            return render_template('crop_recomdation.html', data=["kidneybeans",'green'])
        elif result[0] == 18:
            return render_template('crop_recomdation.html', data=["pigeonpeas",'green'])
        elif result[0] == 13:
            return render_template('crop_recomdation.html', data=["mothbeans",'green'])
        elif result[0] == 14:
            return render_template('crop_recomdation.html', data=["mungbean",'green'])
        elif result[0] == 2:
            return render_template('crop_recomdation.html', data=["blackgram",'green'])
        elif result[0] == 10:
            return render_template('crop_recomdation.html', data=["lentil",'green'])
        elif result[0] == 19:
            return render_template('crop_recomdation.html', data=["pomegranate",'green'])
        elif result[0] == 1:
            return render_template('crop_recomdation.html', data=["banana",'green'])
        elif result[0] == 12:
            return render_template('crop_recomdation.html', data=["mango",'green'])
        elif result[0] == 7:
            return render_template('crop_recomdation.html', data=["grapes",'green'])
        elif result[0] == 21:
            return render_template('crop_recomdation.html', data=["watermelon",'green'])
        elif result[0] == 15:
            return render_template('crop_recomdation.html', data=["muskmelon",'green'])
        elif result[0] == 0:
            return render_template('crop_recomdation.html', data=["apple",'green'])
        elif result[0] == 16:
            return render_template('crop_recomdation.html', data=["orange",'green'])
        elif result[0] == 17:
            return render_template('crop_recomdation.html', data=["papaya",'green'])
        elif result[0] == 4:
            return render_template('crop_recomdation.html', data=["coconut",'green'])
        elif result[0] == 6:
            return render_template('crop_recomdation.html', data=["cotton",'green'])
        elif result[0] == 8:
            return render_template('crop_recomdation.html', data=["jute",'green'])

        else:
            return render_template('crop_recomdation.html', data=['coffee','green'])


    else :
        return render_template('crop_recomdation.html')


@app.route('/load_img')
def load_img():
    global COUNT
    return send_from_directory('static/img', "{}.jpg".format(COUNT-1))


if __name__ == '__main__':
    app.run(debug=os.environ.get('FLASK_DEBUG') == '1')

