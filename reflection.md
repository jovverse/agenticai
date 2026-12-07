# Individual Learning Reflection – Lab 4

### 1. Why did you select this particular application?
Automated student performance analysis represents a classic tabular data science workflow involving messy raw inputs, domain-specific business rules (grading thresholds and attendance criteria), and executive summary reporting. It clearly demonstrates how multi-step data transformations benefit from structured orchestration.

### 2. What is the role of Semantic Kernel in your application?
Semantic Kernel acts as the central orchestration runtime and plugin registry. Instead of tightly coupling Python scripts together, functions are decorated with `@kernel_function` and registered under a named plugin (`StudentAnalytics`), allowing the kernel to discover, validate metadata, and invoke functions uniformly via `KernelArguments`.

### 3. What functions did you develop, and how are they connected?
1. `validate_and_clean_data(file_path)` → outputs cleaned records and audit notes as JSON.
2. `calculate_metrics_and_grades(cleaned_data_json)` → consumes Step 1's JSON output, computes totals/averages/categories, and outputs enriched JSON.
3. `generate_performance_summary(enriched_data_json)` → consumes Step 2's JSON output and produces the final cohort statistical summary.

### 4. How does the service wrapper manage function execution?
`SemanticKernelWorkflowService` encapsulates `Kernel()` setup, plugin registration, and execution loops. Its `run_function_chain()` method iterates through an ordered list of `(plugin_name, function_name, next_arg_name)` tuples, captures each step's `FunctionResult`, saves intermediate JSON snapshots to `outputs/`, and injects the result into the next step's `KernelArguments`.

### 5. How does function chaining improve data processing and automation?
Function chaining eliminates manual handoffs between scripts, enforces a repeatable execution order, isolates failures to specific pipeline stages, and makes individual steps reusable across different workflows without modifying core function logic.

### 6. What challenges did you encounter, and how did you resolve them?
Passing Pandas DataFrames directly between Semantic Kernel functions caused serialization friction when inspecting intermediate states. Converting DataFrames to structured JSON strings (`orient="records"`) with embedded metadata solved both inter-function compatibility and human-readable intermediate logging.

### 7. How would you extend your application to solve a more complex data science problem?
I would wrap `SemanticKernelWorkflowService` in FastAPI endpoints (extending Lab 3) to accept CSV uploads via REST API, add a machine learning plugin using `scikit-learn` to predict end-of-semester dropout risk, and optionally connect a local Ollama LLM to generate personalized advisor feedback for at-risk students.
