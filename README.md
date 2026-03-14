<h1 align="center">🎓 Student Exam Score Prediction</h1>

<p align="center">
A Machine Learning project that predicts student exam scores using study habits and lifestyle factors.
</p>

<p align="center">
Built with <b>Python</b>, <b>XGBoost</b>, and <b>Streamlit</b>.
</p>

<hr>

<h2>📌 Project Overview</h2>

<p>
This project analyzes how different student habits influence academic performance and builds a machine learning model to predict exam scores.
</p>

<p>
The system uses a trained <b>XGBoost Regressor</b> to estimate a student's exam score based on study hours, attendance, sleep patterns, and study methods.
</p>

<p>
An interactive <b>Streamlit web application</b> allows users to input student data and receive real-time predictions.
</p>

<hr>

<h2>📊 Dataset Information</h2>

<p>The dataset contains <b>20,000 student records</b> with the following features:</p>

<table>
<tr>
<th>Feature</th>
<th>Description</th>
</tr>

<tr>
<td>age</td>
<td>Student age</td>
</tr>

<tr>
<td>gender</td>
<td>Male / Female</td>
</tr>

<tr>
<td>course</td>
<td>Student academic program</td>
</tr>

<tr>
<td>study_hours</td>
<td>Daily study hours</td>
</tr>

<tr>
<td>class_attendance</td>
<td>Attendance percentage</td>
</tr>

<tr>
<td>internet_access</td>
<td>Internet availability</td>
</tr>

<tr>
<td>sleep_hours</td>
<td>Daily sleep hours</td>
</tr>

<tr>
<td>sleep_quality</td>
<td>Sleep quality rating</td>
</tr>

<tr>
<td>study_method</td>
<td>Study method (Self / Group / Coaching)</td>
</tr>

<tr>
<td>facility_rating</td>
<td>Educational facility rating</td>
</tr>

<tr>
<td>exam_difficulty</td>
<td>Difficulty level of exam</td>
</tr>

<tr>
<td><b>exam_score</b></td>
<td><b>Target variable</b></td>
</tr>

</table>

<hr>

<h2>🔬 Statistical Analysis</h2>

<p>
Statistical tests were performed to identify features that significantly impact exam scores.
</p>

<h3>Methods Used</h3>

<ul>
<li>One-Way ANOVA for categorical variables</li>
<li>Pearson Correlation for numerical variables</li>
</ul>

<h3>Significant Features</h3>

<ul>
<li>Study Hours</li>
<li>Class Attendance</li>
<li>Sleep Hours</li>
<li>Sleep Quality</li>
<li>Study Method</li>
<li>Facility Rating</li>
</ul>

<p>
These features were selected for training the machine learning model.
</p>

<hr>

<h2>🤖 Machine Learning Models Tested</h2>

<table>
<tr>
<th>Model</th>
<th>Description</th>
</tr>

<tr>
<td>Decision Tree Regressor</td>
<td>Baseline regression model</td>
</tr>

<tr>
<td>AdaBoost Regressor</td>
<td>Boosting ensemble model</td>
</tr>

<tr>
<td><b>XGBoost Regressor</b></td>
<td>Gradient boosting algorithm (Best performing model)</td>
</tr>

</table>

<hr>

<h2>⚙️ Model Performance</h2>

<table>
<tr>
<th>Metric</th>
<th>Value</th>
</tr>

<tr>
<td>R² Score</td>
<td>0.73</td>
</tr>

<tr>
<td>Training Samples</td>
<td>16,000</td>
</tr>

<tr>
<td>Testing Samples</td>
<td>4,000</td>
</tr>

</table>

<h3>Best Hyperparameters</h3>

<pre>
colsample_bytree: 0.7
learning_rate: 0.05
max_depth: 3
n_estimators: 300
subsample: 0.7
</pre>

<hr>

<h2>🖥 Streamlit Web Application</h2>

<p>
The project includes an interactive web interface built with Streamlit where users can input:
</p>

<ul>
<li>Study Hours</li>
<li>Class Attendance</li>
<li>Sleep Hours</li>
<li>Sleep Quality</li>
<li>Study Method</li>
<li>Facility Rating</li>
</ul>

<p>
The system predicts the expected exam score instantly using the trained machine learning model.
</p>

<hr>

<h2>📂 Project Structure</h2>

<pre>
Exam-Score-Prediction
│
├── app.py
├── xgboost_model.pkl
├── encoder.pkl
├── requirements.txt
├── README.md
└── Exam_Score_Prediction.csv
</pre>

<hr>

<h2>🚀 How to Run the Project</h2>

<h3>1. Clone the Repository</h3>

<pre>
git clone https://github.com/ItsMukundKumar/Student-Exam-Score-Prediction.git
</pre>

<h3>2. Navigate to the Project Folder</h3>

<pre>
cd exam-score-prediction
</pre>

<h3>3. Install Dependencies</h3>

<pre>
pip install -r requirements.txt
</pre>

<h3>4. Run the Application</h3>

<pre>
streamlit run app.py
</pre>

<hr>

<h2>📈 Future Improvements</h2>

<ul>
<li>Add feature importance visualization</li>
<li>Improve dashboard UI</li>
<li>Deploy the application online</li>
<li>Add model comparison charts</li>
</ul>

<hr>

<h2>👨‍💻 Author</h2>

<p>
Machine Learning project developed for learning and portfolio purposes.
</p>