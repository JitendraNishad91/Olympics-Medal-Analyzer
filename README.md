# 🏅 Olympics Medal Analyzer

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)
![Machine Learning](https://img.shields.io/badge/ML-Random%20Forest%20%7C%20Gradient%20Boosting-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

> An interactive data visualization and machine learning application for analyzing Olympic Games data from 1896-2024, featuring medal predictions, country comparisons, and athlete insights.

![Olympics Banner](https://upload.wikimedia.org/wikipedia/commons/thumb/5/5c/Olympic_rings_without_rims.svg/1200px-Olympic_rings_without_rims.svg.png)

## ✨ Features

### 📊 Data Visualization
- **Medal Tally** - Filter medals by year (1896-2024) and country
- **Overall Analysis** - Statistics on editions, hosts, sports, events, nations, and athletes
- **Country-wise Analysis** - Performance trends, sport heatmaps, top athletes
- **Athlete Analysis** - Age distributions, height vs weight, gender participation trends

### 🤖 Machine Learning Predictions
- **Medal Predictor** - Predict medal chances based on athlete attributes
- **Country Performance Analysis** - Trends and top sports identification
- **Future Predictions** - Predict 2028 LA Olympics medal counts
- **Age Analysis** - Optimal age groups for different sports

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/JitendraNishad91/Olympics-Medal-Analyzer.git
cd Olympics-Medal-Analyzer

# Install dependencies
pip install -r requirements.txt

# Run the application
streamlit run app.py
```

The app will open at `http://localhost:8501`

## 📁 Project Structure

```
Olympics-Medal-Analyzer/
├── app.py                 # Main Streamlit application
├── preprocessor.py        # Data preprocessing module
├── helper.py              # Helper functions for data analysis
├── machine_learning.py    # ML models for predictions
├── update_2024.py         # Script to add 2024 Olympics data
├── athlete_events.csv      # Historical Olympics data (1896-2016)
├── paris_2024_olympics.csv # Paris 2024 Olympics data
├── noc_regions.csv        # NOC to country mapping
└── requirements.txt       # Python dependencies
```

## 🛠️ Technologies Used

| Category | Technologies |
|----------|-------------|
| **Framework** | Streamlit |
| **Data Processing** | Pandas, NumPy |
| **Visualization** | Plotly, Seaborn, Matplotlib |
| **Machine Learning** | Scikit-learn (Random Forest, Gradient Boosting) |
| **Deployment** | Streamlit Cloud, Heroku |

## 📈 ML Models

### Medal Predictor
```python
RandomForestClassifier(n_estimators=100, max_depth=10)
```
Predicts medal chances based on:
- Age
- Height
- Weight
- Sex
- Sport

### Future Medal Predictor
```python
GradientBoostingRegressor(n_estimators=50, max_depth=3)
```
Predicts future medal counts using historical trends

## 📊 Dataset

| Dataset | Years | Records |
|---------|-------|---------|
| Historical Olympics | 1896-2016 | 271,116 |
| Paris 2024 | 2024 | 10,000+ athletes |
| NOC Regions | All | 230 countries |

## 🎯 Use Cases

1. **Sports Analysts** - Analyze country and athlete performance
2. **Data Scientists** - Explore ML applications in sports
3. **Olympics Enthusiasts** - Interactive data exploration
4. **Researchers** - Historical trends and pattern analysis

## 📸 Screenshots

### Medal Tally
![Medal Tally](screenshot-medal-tally.png)

### ML Predictions
![ML Predictions](screenshot-ml.png)

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Jitendra Nishad**
- GitHub: [@JitendraNishad91](https://github.com/JitendraNishad91)

## 🙏 Acknowledgments

- Dataset source: [Kaggle - Olympics Historical Data](https://www.kaggle.com/heesoo37/120-years-of-olympic-history)
- Paris 2024 Data: [paris2024-data](https://github.com/taniki/paris2024-data)

---

⭐ Star this repo if you find it helpful!

📌 Built with ❤️ using Streamlit and Scikit-learn
