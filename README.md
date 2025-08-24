# 🎓 Student Mark Checking Portal

A comprehensive full-stack web application for checking student marks with integrated Machine Learning predictions for performance comments.

![Project Demo](https://img.shields.io/badge/Demo-Live-brightgreen) ![Python](https://img.shields.io/badge/Python-3.8+-blue) ![Flask](https://img.shields.io/badge/Flask-2.0+-red) ![ML](https://img.shields.io/badge/ML-DecisionTree-orange)

## 📋 Project Overview

This demonstration project showcases a complete student management system that allows students to check their academic performance through a clean, intuitive web interface. The system combines traditional grade calculation with machine learning to provide intelligent feedback on student performance.

### ✨ Key Features

- **🔍 Student Lookup**: Search by Name, Section, and Student ID
- **📊 Comprehensive Results**: View marks across all subjects with calculations
- **🤖 AI-Powered Comments**: Machine Learning predictions combined with rule-based feedback
- **📱 Responsive Design**: Works seamlessly across desktop and mobile devices
- **📈 Grade Analytics**: Automatic percentage calculation and grade assignment

## 🏗️ Architecture

### Technology Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| **Backend** | Python (Flask) | RESTful API server and business logic |
| **Frontend** | HTML5 + CSS3 + JavaScript | User interface and client-side interactions |
| **Data Storage** | CSV + Excel | Student records and academic data |
| **Machine Learning** | scikit-learn Decision Tree | Comment prediction model |
| **Styling** | Custom CSS | Responsive design with background themes |

### Project Structure

```
student-portal/
├── app.py                    # Main Flask application
├── requirements.txt          # Python dependencies
├── data_students.csv         # Primary dataset (200 students)
├── data_students.xlsx        # Excel format dataset
├── model/
│   └── comment_model.pkl     # Trained ML model
├── templates/
│   └── index.html           # Main web interface
└── static/
    ├── style.css            # Styling and responsive design
    └── script.js            # Client-side JavaScript logic
```

## 📊 Dataset Information

The system contains **200 synthetic student records** distributed across 4 sections:

- **Section A**: 50 students (ID1001-ID1050)
- **Section B**: 50 students (ID1051-ID1100)  
- **Section C**: 50 students (ID1101-ID1150)
- **Section D**: 50 students (ID1151-ID1200)

### Subject Coverage
- Tamil/French (Language)
- English
- Mathematics
- Physics
- Computer Science/Biology
- Chemistry

Each record includes individual subject marks, total score, percentage, grade, and AI-generated performance comments.

## 🚀 Quick Start Guide

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation Steps

1. **Clone or Download** the project files to your local machine

2. **Create Virtual Environment** (Recommended)
   ```bash
   python -m venv .venv
   ```

3. **Activate Virtual Environment**
   ```bash
   # Windows
   .venv\Scripts\activate
   
   # macOS/Linux
   source .venv/bin/activate
   ```

4. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Launch Application**
   ```bash
   python app.py
   ```

6. **Access Portal**
   Open your browser and navigate to: `http://localhost:7860/`

## 🎯 How to Use

### Student Search

1. **Enter Required Information:**
   - **Full Name**: Exact name as recorded in dataset
   - **Section**: Choose from A, B, C, or D
   - **Student ID**: Format ID1001, ID1002, etc.

2. **Submit Query**: Click the search button to retrieve results

3. **View Results**: The system displays:
   - Individual subject marks
   - Total score and percentage
   - Assigned grade
   - AI-generated performance comment

### Sample Test Data

Try these sample entries to test the system:

| Name | Section | ID | Expected Result |
|------|---------|----|----|
| Student Name 1 | A | ID1001 | Full academic record |
| Student Name 25 | A | ID1025 | Mid-range performance |
| Student Name 51 | B | ID1051 | Section B record |

## 🤖 Machine Learning Component

### Model Details

- **Algorithm**: Decision Tree Classifier
- **Purpose**: Predicts performance comment labels based on subject marks
- **Training Data**: Derived from the 200-student synthetic dataset
- **Output**: Categorical performance labels combined with rule-based messaging

### Comment Generation Process

1. **ML Prediction**: Decision tree analyzes subject-wise performance
2. **Rule-Based Enhancement**: Additional logic for comprehensive feedback
3. **Combined Output**: Merged ML prediction with contextual messages

## 🛠️ Dependencies

Core packages required (see `requirements.txt`):

- **Flask**: Web framework for backend API
- **pandas**: Data manipulation and CSV/Excel handling
- **scikit-learn**: Machine learning model training and prediction
- **openpyxl**: Excel file processing support

## 🎨 UI/UX Features

- **Clean Interface**: Minimalist design focusing on usability
- **Responsive Layout**: Adapts to different screen sizes
- **Visual Feedback**: Clear success/error messages
- **Background Themes**: Aesthetic background imagery
- **Form Validation**: Client-side input verification

## 🔧 Configuration

### Port Configuration
The application runs on port `7860` by default. To change:

```python
# In app.py
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=YOUR_PREFERRED_PORT, debug=True)
```

### Dataset Modification
To use your own dataset:
1. Replace `data_students.csv` with your data
2. Ensure columns match the expected format
3. Retrain the ML model if needed

## 🚨 Troubleshooting

### Common Issues

**Port Already in Use**
```bash
# Find and kill process using port 7860
# Windows: netstat -ano | findstr :7860
# macOS/Linux: lsof -i :7860
```

**Module Not Found**
```bash
# Ensure virtual environment is activated
# Reinstall requirements
pip install -r requirements.txt --force-reinstall
```

**Student Not Found**
- Verify exact name spelling and capitalization
- Confirm section letter (A/B/C/D)
- Check ID format (ID1001, not 1001)

## 📝 Contributing

This is a demonstration project, but contributions are welcome:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is for educational and demonstration purposes. Feel free to use and modify as needed.

## 🙏 Acknowledgments

- Background imagery: As specified in project assets
- Synthetic dataset: Generated for demonstration purposes
- ML model: Built using scikit-learn framework

---

**Ready to explore student performance analytics? Start the application and begin your journey!** 🎓✨
