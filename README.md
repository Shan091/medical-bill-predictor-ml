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
* **Machine Learning:** Python, TensorFlow/Keras, Scikit-Learn, Pandas, NumPy
* **Backend:** Django (Python)
* **Frontend:** HTML5, CSS3 (Custom Apple-inspired UI)
* **Database:** SQLite
* **Security:** python-dotenv for environment variable management

## 📊 Dataset
The model was trained on the **Medical Cost Personal Datasets** (available on Kaggle). It contains 1,338 records of patient demographics (age, sex, BMI, children, smoking status, region) mapped to their billed medical expenses.

## 🧠 Under the Hood: The Machine Learning Pipeline
This model was specifically engineered to handle right-skewed medical cost data and extreme outliers (e.g., the compounding cost of smoking + high BMI).

1. **Data Preprocessing:** Implemented one-hot encoding for categorical variables (Region, Sex, Smoker) and applied a Normalization layer for numerical scaling.
2. **Logarithmic Transformation:** Converted the target variable (cost in dollars) to a natural log scale (`np.log`) during training to stabilize variance and significantly improve the model's ability to learn extreme high-dollar outliers. Predictions are exponentially reversed (`np.exp`) for the user.
3. **Hyperparameter Tuning:** Utilized Grid Search to find the optimal architecture (128-unit dense layers, 0.0001 learning rate, batch size of 16).
4. **Early Stopping:** Monitored validation loss to automatically halt training and restore the best weights, successfully preventing overfitting.

---

## 📋 Prerequisites
Before you begin, ensure you have the following installed on your local machine:
* Python 3.8+
* Git
* A modern web browser

## ⚙️ Installation

1. **Clone the Repository**

   ```bash
   git clone [https://github.com/Shan091/medical-bill-predictor-ml.git](https://github.com/Shan091/medical-bill-predictor-ml.git)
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
    pip install django pandas numpy tensorflow python-dotenv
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

6. **Run the Development Server**

    ```bash
    python manage.py runserver
    ```

Navigate to http://127.0.0.1:8000/ in your browser to start predicting!





    