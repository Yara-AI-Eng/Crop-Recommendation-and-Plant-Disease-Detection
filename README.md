# Crop Recommendation and Plant Disease Detection

Graduation project, October 6 University, 2025.

A Flask web application that helps farmers in two ways:

1. **Plant disease detection:** upload a photo of a leaf and get the predicted disease for the crop.
2. **Crop recommendation:** enter soil and climate values and get the most suitable crop.

The app also includes user accounts with subscription plans and a page listing recommended supplements.

> **Note:** This project is built on top of two open-source projects. See [Credits and Attribution](#credits-and-attribution) below.

## Features

- Leaf image classification for five crops: corn (maize), cotton, grape, potato and tomato
- Crop recommendation from 7 inputs: nitrogen (N), phosphorus (P), potassium (K), temperature, humidity, soil pH and rainfall
- Disease information and supplement suggestions
- User registration and login with subscription plans (data stored in SQL Server)

## How It Works

**Disease detection.** The uploaded image is resized to 224x224, normalized, and passed to a Keras CNN model trained for the selected crop (VGG19 and InceptionV3 backbones). The predicted class is shown with its disease information.

| Crop | Classes |
|------|---------|
| Corn | Blight, Common Rust, Gray Leaf Spot, Healthy |
| Cotton | Diseased Leaf, Diseased Plant, Fresh Leaf, Fresh Plant |
| Grape | Black Rot, Esca (Black Measles), Leaf Blight, Healthy |
| Potato | Early Blight, Late Blight, Healthy |
| Tomato | Bacterial Spot, Early Blight, Late Blight, Leaf Mold, Septoria Leaf Spot, Spider Mites, Target Spot, Yellow Leaf Curl Virus, Mosaic Virus, Healthy |

**Crop recommendation.** A Random Forest model takes the 7 soil and climate values and predicts one of 22 crops.

## Tech Stack

Python, Flask, Flask-SQLAlchemy, Flask-Login, SQL Server, Keras / TensorFlow, scikit-learn, OpenCV, pandas, NumPy, HTML / CSS / JavaScript.

## Project Structure

```
.
├── app/                  # Main web application (app.py, templates/, static/, CSV and .pkl files)
├── smartcrop/            # SmartCrop crop-recommendation code and dataset (see Credits)
├── README.md
└── .gitignore
```

## Model Files

The trained `.h5` models are too large for GitHub (77 to 90 MB each). Download them and place them inside `app/`:

- `AG_Corn_Plant_VGG19 .h5`: [download](https://drive.google.com/file/d/1YVTgsyB4FAtDD3-mYGQmK5gxHaQvUQIR/view?usp=drive_link)
- `AG_COTTON_plant_VGG19.h5`: [download](https://drive.google.com/file/d/13QOG2Af4rqG-sJXB6MCCLeQ4Iy7PuKr9/view?usp=drive_link)
- `AI_Grape.h5`: [download](https://drive.google.com/file/d/1ySpuIl7xK4JHWGH7thbV2Ion37WqOkwq/view?usp=drive_link)
- `AI_Potato_VGG19.h5`: [download](https://drive.google.com/file/d/1z_XmpXlbgAJRVgKqAnqZxuZlCgw3mCeo/view?usp=drive_link)
- `AI_Tomato_model_inception.h5`: [download](https://drive.google.com/file/d/1WdZo5AJkXLKpGL8ycKoy3J5pdOF3HUqX/view?usp=drive_link)

## Getting Started

**Requirements:** Python 3.8+, SQL Server with ODBC Driver 17, and the model files above.

```bash
git clone https://github.com/Yara-AI-Eng/Crop-Recommendation-and-Plant-Disease-Detection.git
cd Crop-Recommendation-and-Plant-Disease-Detection/app
pip install flask flask-sqlalchemy flask-login pyodbc opencv-python tensorflow scikit-learn pandas numpy joblib
```

1. Create a SQL Server database named `PlantDB`. The app creates the `users` and `plans` tables on first run, so add your subscription plans to the `plans` table.
2. Update the database connection string in `app.py` if your server is not `localhost`.
3. Run the app:

```bash
python app.py
```

4. Open `http://127.0.0.1:5000` in your browser.

## Credits and Attribution

This project combines and extends the work of two open-source projects. All credit for the original work goes to their authors.

- **Plant Disease Detection Web Application** by Vishvanath Metkari: [https://github.com/ervishuu/Plant-disease-detection](https://github.com/ervishuu/Plant-disease-detection). The disease detection models, the crop recommendation model files, and the base web application come from this project. Its datasets are from Kaggle: [Tomato](https://www.kaggle.com/kaustubhb999/tomatoleaf), [Maize](https://www.kaggle.com/smaranjitghose/corn-or-maize-leaf-disease-dataset), [Cotton](https://www.kaggle.com/janmejaybhoi/cotton-disease-dataset), [Grape](https://www.kaggle.com/piyushmishra1999/plantvillage-grape), [Potato](https://www.kaggle.com/muhammadardiputra/potato-leaf-disease-dataset).
- **SmartCrop: Intelligent Crop Recommendation** by Ayush Agnihotri: [https://github.com/AyushAgnihotri2025/SmartCrop](https://github.com/AyushAgnihotri2025/SmartCrop). The SmartCrop dataset, GaussianNB training script and related code come from this project.

**Our contribution:** we integrated the two projects into one application and added user registration and login, subscription plans backed by a SQL Server database, and the supplements page.

## Team

- Yara Ramadan
- Nada Hamdy
- Yahia Ibrahim
- Yusif Munier
- Mahmoud Alsayed
- Nora Ahmed
- Arwa Hegazi
- Mariam Agha
- Supervisor: Hossam AL-behairy

## License

Each original project keeps its own license. See the `LICENSE` file included from SmartCrop. The Plant Disease Detection project does not specify a license. This project is for educational purposes.
