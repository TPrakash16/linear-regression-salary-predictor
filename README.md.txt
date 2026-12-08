# Salary Prediction Using Linear Regression

A beginner-friendly Machine Learning project that uses **Simple Linear Regression** to predict an employee's salary based on their years of experience.

## 📌 Project Overview

This project demonstrates an end-to-end Machine Learning workflow using Python and Scikit-learn.

The objective is to understand the relationship between years of experience and salary, train a Linear Regression model, and predict salaries for new experience values.

### Key Objectives

- Explore and structure the dataset using Pandas.
- Split the dataset into training and testing sets.
- Build and train a Simple Linear Regression model.
- Predict salaries based on years of experience.
- Evaluate model performance using MSE and R² Score.
- Visualize actual data points and the regression line using Matplotlib.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Scikit-learn | Model training and evaluation |
| Jupyter Notebook | Development environment |

## 📊 Model Results

The Linear Regression model produced the following results:

| Evaluation Metric | Result |
|---|---:|
| Slope (m) | 5269.8276 |
| Intercept (c) | 18103.4483 |
| Mean Squared Error (MSE) | 1081116.96 |
| R² Score | 0.9971 |

### Model Interpretation

- **Slope:** The predicted salary increases by approximately 5,269.83 units for every additional year of experience.
- **Intercept:** The predicted salary at zero years of experience is approximately 18,103.45 units.
- **MSE:** Measures the average squared difference between actual and predicted salaries.
- **R² Score:** The model explains approximately 99.71% of the variation in salary in the evaluated test data.

### Regression Equation

The model learned the following linear relationship:

`Salary = 5269.83 × Experience + 18103.45`

### 📈 Regression Visualization

The regression plot illustrates:
- Blue dots represent actual salary observations.
- The red line represents the fitted Linear Regression model.

<!-- Add your plot after saving it as regression_plot.png -->

![Linear Regression Plot](regression_plot.png)

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/linear-regression-salary-predictor.git
```

### 2. Navigate to the project folder

```bash
cd linear-regression-salary-predictor
```

### 3. Install the required libraries

```bash
pip install pandas numpy matplotlib scikit-learn jupyter
```

### 4. Launch Jupyter Notebook

```bash
jupyter notebook
```

### 5. Open and run the notebook

Open the project notebook and execute the cells sequentially to explore the dataset, train the model, generate predictions, and evaluate performance.

## 🔮 Sample Prediction

The trained model can predict salary for a new experience value.

Example: Predicting salary for 5 years of experience.

```python
new_data = pd.DataFrame({
    'YearsExperience': [5]
})

prediction = model.predict(new_data)

print("Predicted Salary:", prediction[0])
```

**Predicted Salary:** 44,452.59 units.

## 📚 What I Learned

- Understanding Simple Linear Regression.
- Working with independent and dependent variables.
- Training and testing Machine Learning models.
- Making predictions using Scikit-learn.
- Evaluating regression models using MSE and R² Score.
- Visualizing regression results using Matplotlib.

## ⚠️ Project Limitations

- The dataset contains only 10 records.
- The model assumes a linear relationship between experience and salary.
- A high R² score on a small dataset does not guarantee strong performance on real-world salary data.

## 👨‍💻 Author

**Prakash**

Aspiring Data Analyst | Python | SQL | Excel | Power BI | Machine Learning

---

*This project was developed as part of my Machine Learning learning journey.*