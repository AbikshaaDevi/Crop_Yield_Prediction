# Crop Yield Prediction

This repository contains a **Crop Yield Prediction** project that uses machine learning techniques to forecast crop yield based on agricultural, climatic, and environmental features.

## Features
- Data preprocessing and handling missing values
- Exploratory data analysis and visualization
- Feature selection and engineering
- Model training using:
  - Linear Regression
  - Random Forest
  - XGBoost or other ensemble models
- Model evaluation with appropriate metrics (MAE, RMSE, R²)

## Tech Stack
- **Python**
- **Pandas, NumPy, Matplotlib, Seaborn**
- **Scikit-learn, XGBoost**
- **Jupyter Notebook**

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/AbikshaaDevi/Crop_Yield_Prediction.git
   cd Crop_Yield_Prediction
   ```
2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
1. Launch the Jupyter notebooks to perform EDA and model training:
   ```bash
   jupyter notebook
   ```
2. Tune hyperparameters or try different features to improve prediction accuracy.

## Dataset
- The dataset includes variables such as rainfall, temperature, crop type, soil type, fertilizer usage, and historical yield.
- Source: [Kaggle](https://www.kaggle.com/), [Indian Government Open Data](https://data.gov.in/), or similar.

## Folder Structure
```
Crop_Yield_Prediction/
│-- data/               # Raw and processed datasets
│-- notebooks/          # Jupyter notebooks for EDA and modeling
│-- models/             # Saved model files (if any)
│-- requirements.txt    # Dependencies
│-- README.md           # Project documentation
```

## Future Improvements
- Add spatial data (e.g., geolocation, NDVI)
- Deploy the model using Flask or Streamlit
- Build a dashboard for real-time prediction

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
