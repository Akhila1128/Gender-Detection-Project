# Gender Detection using Machine Learning + Flask

## 📌 Project Overview

This project is a simple **Gender Detection Web Application** built using **Machine Learning and Flask**.
It predicts the gender (Male/Female) based on a given name using a classification model trained on a CSV dataset.

---

## 🚀 Features

* Predict gender from user input name
* Machine Learning classification model
* Web interface using Flask
* Simple and user-friendly UI
* CSV-based dataset training

---

## 🛠️ Technologies Used

* Python
* Flask
* Pandas
* Scikit-learn
* HTML
* CSS
* Joblib

---

## 📂 Project Structure

```

Gender-Detection-Project/
│
├── app.py
├── train_model.py
├── gender_dataset.csv
├── model.pkl
├── vectorizer.pkl
├── requirements.txt
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── README.md

```

---

## 📊 Dataset Format

The dataset used is a CSV file with the following structure:

| ID | Name    | Gender |
| -- | ------- | ------ |
| 1  | KANOJ   | MALE   |
| 2  | SNEHA   | FEMALE |
| 3  | RAHUL   | MALE   |
| 4  | PRIYA   | FEMALE |
| 5  | ARJUN   | MALE   |
| 6  | DIVYA   | FEMALE |
| 7  | VIKRAM  | MALE   |
| 8  | POOJA   | FEMALE |
| 9  | KARTHIK | MALE   |
| 10 | ANJALI  | FEMALE |
| 11 | AKHILA  | FEMALE |
---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/gender-detection-project.git
cd gender-detection-project
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Train the Model

```bash
python train_model.py
```

### 4. Run the Flask App

```bash
python app.py
```

---

## 🌐 Run the Application

Open your browser and go to:

```
http://127.0.0.1:5000
```

---

## 🧠 How It Works

1. User enters a name in the input field
2. Name is converted into numerical features using CountVectorizer
3. Trained ML model predicts gender
4. Result is displayed on the webpage

---

## 📈 Algorithm Used

* Multinomial Naive Bayes Classifier

---

## 📌 Output Example

```
Input: Rahul
Output: MALE

Input: Sneha
Output: FEMALE
```

---

## 🎯 Future Improvements

* Increase dataset size for better accuracy
* Improve UI design
* Deploy project on cloud (Heroku / Render / AWS)
* Add real-time prediction API

---

## 👨‍💻 Author

Developed as a Machine Learning + Flask mini project for learning classification and web integration.

---

## 📜 License

This project is open-source and free to use for educational purposes.
