# Medical Insurance Cost Predictor 🩺

An end-to-end Machine Learning web application that predicts individual medical insurance costs based on patient demographics and health factors. 

This project encompasses the entire data science lifecycle: from exploratory data analysis and mathematical preprocessing to hyperparameter tuning a Deep Neural Network, and finally deploying the model via a full-stack Django web interface.

## 🌟 Features
* **Real-time Predictions:** Users can input patient data via a clean, UI and instantly receive a predicted medical bill.
* **Optimized Deep Learning Model:** Powered by a deeply tuned TensorFlow/Keras Neural Network.
* **Persistent Database:** All predictions are securely saved to a backend SQLite database using Django's ORM for historical tracking.
* **Admin Dashboard:** Includes a secure backend dashboard for administrators to view and manage prediction records.

## 🛠️ Tech Stack
* **Machine Learning:** Python, TensorFlow/Keras, Scikit-Learn, Pandas, NumPy
* **Backend:** Django (Python)
* **Frontend:** HTML5, CSS3 
* **Database:** SQLite

## 🧠 Under the Hood: The Machine Learning Pipeline
This model was specifically engineered to handle right-skewed medical cost data and extreme outliers (e.g., the compounding cost of smoking + high BMI).

1. **Data Preprocessing:** Implemented one-hot encoding for categorical variables (Region, Sex, Smoker) and applied a Normalization layer for numerical scaling.
2. **Logarithmic Transformation:** Converted the target variable (cost in dollars) to a natural log scale (`np.log`) during training to stabilize variance and significantly improve the model's ability to learn extreme high-dollar outliers. Predictions are exponentially reversed (`np.exp`) for the user.
3. **Hyperparameter Tuning:** Utilized Grid Search to find the optimal architecture (128-unit dense layers, 0.0001 learning rate, batch size of 16).
4. **Early Stopping:** Monitored validation loss to automatically halt training and restore the best weights, successfully preventing overfitting.

---

## ⚙️ Installation

Follow these steps to download the code and install the necessary tools on your machine.

**1. Clone the repository**
```bash
git clone [https://github.com/YOUR-USERNAME/medical-bill-predictor-ml.git](https://github.com/YOUR-USERNAME/medical-bill-predictor-ml.git)
cd medical-bill-predictor-ml