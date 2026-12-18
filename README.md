# Medical Insurance Cost Predictor 🩺

An end-to-end Machine Learning web application that predicts individual medical insurance costs based on patient demographics and health factors. 

This project encompasses the entire data science lifecycle: from exploratory data analysis and mathematical preprocessing to hyperparameter tuning a Deep Neural Network, and finally deploying the model via a full-stack Django web interface.

## 🌟 Features
* **Real-time Predictions:** Users can input patient data via a clean UI and instantly receive a predicted medical bill.
* **Optimized Deep Learning Model:** Powered by a deeply tuned TensorFlow/Keras Neural Network.
* **Persistent Database:** All predictions are securely saved to a backend SQLite database using Django's ORM for historical tracking.
* **Full CRUD Functionality:** Users can view, edit, recalculate, and delete their past prediction records.
* **Secure Authentication:** Features full user registration, login, and secure POST-based logout routing.

## 🛠️ Tech Stack
* **Machine Learning:** Python, TensorFlow/Keras, Pandas, NumPy
* **Backend:** Django + Django REST Framework (token auth, JSON API)
* **Frontend:** React 19 + Vite, plain CSS (custom Apple-inspired UI)
* **Database:** SQLite
* **Security:** python-dotenv for environment variable management

## 📊 Dataset
The model was trained on the **Medical Cost Personal Datasets** (available on Kaggle). It contains 1,338 records of patient demographics (age, sex, BMI, children, smoking status, region) mapped to their billed medical expenses.

## 🧠 Under the Hood: The Machine Learning Pipeline
This model was specifically engineered to handle right-skewed medical cost data and extreme outliers (e.g., the compounding cost of smoking + high BMI).

1. **Data Preprocessing:** Implemented one-hot encoding for categorical variables (Region, Sex, Smoker) and applied a Normalization layer for numerical scaling.
2. **Logarithmic Transformation:** Converted the target variable (cost in dollars) to a natural log scale (`np.log`) during training to stabilize variance and significantly improve the model's ability to learn extreme high-dollar outliers. Predictions are exponentially reversed (`np.exp`) for the user.
3. **Hyperparameter Tuning:** Utilized Grid Search to find the optimal architecture (two hidden ReLU layers, 64 then 128 units, 0.0001 learning rate, batch size of 16).
4. **Early Stopping:** Monitored validation loss to automatically halt training and restore the best weights, successfully preventing overfitting.

The served model is a small feed-forward **regression** network — `8 features → Normalization → Dense(64, ReLU) → Dense(128, ReLU) → Dense(1, linear)`. It is not a classifier: it outputs a single continuous value (log-dollars), and the API converts it back with `np.exp`.

## 🏋️ Training the Model

The training script is included, so the committed `predictor/final_insurance_model.keras` can be reproduced from scratch:

```bash
# 1. Download insurance.csv from Kaggle and place it in data/
# 2. Train (grid search over units / learning rate / batch size)
python ml/train.py --data data/insurance.csv

# Faster: train only the already-tuned configuration
python ml/train.py --data data/insurance.csv --quick
```

The script writes `predictor/final_insurance_model.keras` and prints MAE / RMSE / R² in dollars. It builds the exact 8-column input row the API sends, so no view code changes are needed.

---

## 📋 Prerequisites
Before you begin, ensure you have the following installed on your local machine:
* Python 3.8+
* Git
* A modern web browser

## ⚙️ Installation

1. **Clone the Repository**

   ```bash
   git clone https://github.com/Shan091/medical-bill-predictor-ml.git
   cd medical-bill-predictor-ml
   ```


2. **Set up Virtual Environment**

    ```bash
    python -m venv .venv
    # On Windows: .venv\Scripts\activate
    # On macOS/Linux: source .venv/bin/activate 
    ```

3. **Install Dependencies**

    ```bash
    pip install -r requirements.txt
    ```

4. **Environment Variables**

    ```bash
    SECRET_KEY=your-secure-django-secret-key-here
    DEBUG=True
    ```

5. **Initialize Database & Admin**

    ```bash
    python manage.py migrate
    python manage.py createsuperuser
    ```

6. **Run the Backend**

    ```bash
    python manage.py runserver
    ```

7. **Run the Frontend**

    ```bash
    cd frontend
    npm install
    npm run dev
    ```

Open http://localhost:5173 in your browser, register an account, and start predicting. The React dev server calls the Django API at `http://127.0.0.1:8000`.





    