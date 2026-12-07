# Lab 4: Building a Semantic Kernel Service Wrapper with Function Chains

**Student Name:** [Your Full Name]  
**Registration Number:** [Your Registration Number]  
**Program:** B.Sc. Data Science – Third Year  

## 1. Problem Statement & Objectives
Manual execution of multi-step data cleaning, metric computation, and reporting scripts is error-prone and difficult to maintain. This project implements a modular **Microsoft Semantic Kernel Service Wrapper** in Python that orchestrates native data science functions into an automated sequential pipeline for **Student Performance Analysis**.

**Key Objectives:**
- Register reusable Pandas data processing functions as Semantic Kernel plugins using `@kernel_function`.
- Build a decoupled `SemanticKernelWorkflowService` wrapper to invoke functions individually or in chained pipelines.
- Enforce input validation, anomaly handling, and intermediate state logging without external commercial API dependencies.

## 2. Dataset Description
`data/student_marks.csv` contains 10 student academic records with columns:
- `student_id`: Unique student identifier (`S001`–`S010`)
- `name`: Full name of the student
- `math`, `science`, `english`: Subject scores on a `0–100` scale (includes intentional missing values and out-of-bounds scores like `105` and `-10` to test data validation)
- `attendance_pct`: Attendance percentage (`0–100`)

## 3. Architecture & Function Chain Flow
```text
[data/student_marks.csv]
          │
          ▼  (file_path)
┌───────────────────────────────────────────┐
│ Step 1: validate_and_clean_data           │ ──► outputs/step_1_validate_and_clean_data.json
└───────────────────────────────────────────┘
          │
          ▼  (cleaned_data_json)
┌───────────────────────────────────────────┐
│ Step 2: calculate_metrics_and_grades      │ ──► outputs/step_2_calculate_metrics_and_grades.json
└───────────────────────────────────────────┘
          │
          ▼  (enriched_data_json)
┌───────────────────────────────────────────┐
│ Step 3: generate_performance_summary      │ ──► outputs/final_performance_report.json
└───────────────────────────────────────────┘
```

## 4. Installation & Execution
```bash
# 1. Clone repository
git clone https://github.com/<your-username>/Lab04-SemanticKernel-FunctionChains.git
cd Lab04-SemanticKernel-FunctionChains

# 2. Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the workflow
python main.py
```

## 5. Function & Service Wrapper Breakdown
- **`validate_and_clean_data`**: Verifies file existence and schema, flags out-of-range marks (`< 0` or `> 100`), and imputes missing subject marks using subject medians.
- **`calculate_metrics_and_grades`**: Computes total marks, percentage averages, and assigns academic tiers (`Distinction`, `First Class`, `Pass`, `At Risk`).
- **`generate_performance_summary`**: Aggregates cohort statistics (mean, median, standard deviation, subject averages), identifies top performers, and flags at-risk students.
- **`SemanticKernelWorkflowService`**: Initializes the Semantic Kernel instance, registers `StudentAnalyticsPlugin`, executes standalone or chained steps via `KernelArguments`, and persists intermediate JSON outputs.

## 6. Testing Results & Learning Outcomes
- **Individual Invocation:** Verified `validate_and_clean_data` independently cleans missing math score for `S004` and out-of-range scores for `S007` (`105`) and `S009` (`-10`).
- **Chained Execution:** Confirmed seamless JSON handoff across all 3 functions, generating `final_performance_report.json`.
- **Error Handling:** Confirmed missing file paths and malformed JSON payloads raise descriptive `RuntimeError` exceptions cleanly.
