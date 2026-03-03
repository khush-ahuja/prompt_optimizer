\# Prompt Optimization Framework



A modular prompt optimization framework built with \*\*DSPy\*\* and \*\*Ollama\*\*, featuring automated evaluation, strategy selection, and experiment logging.



This project demonstrates structured prompt optimization using COPRO while maintaining clean, extensible architecture suitable for experimentation and research.



---



\## 🚀 Features



\- 🔧 Config-driven architecture

\- 🤖 Local LLM integration via Ollama

\- 🧠 DSPy COPRO optimization

\- 📊 Baseline vs optimized evaluation

\- 📝 Structured experiment logging (JSON)

\- 🔀 Strategy auto-selection layer

\- 🧱 Modular task design (plug-and-play tasks)

\- 🔐 Secure GitHub SSH integration



---



\## 🏗 Project Structure



```

prompt\_optimizer/

│

├── core/

│   ├── engine.py

│   ├── config\_loader.py

│   └── strategy\_selector.py

│

├── tasks/

│   ├── sentiment\_task.py

│   └── extraction\_task.py

│

├── evaluation/

│   └── experiment\_logger.py

│

├── llm/

│   └── ollama\_lm.py

│

├── configs/

│   └── config.yaml

│

└── main.py

```



---



\## 🧠 How It Works



1\. Load configuration from YAML  

2\. Load modular tasks (Sentiment / Extraction)  

3\. Auto-select optimization strategy  

4\. Compute baseline performance  

5\. Run COPRO prompt optimization  

6\. Evaluate optimized prompt  

7\. Log experiment results  



---



\## 📊 Example Output



```

===== STRATEGY AUTO-SELECTION ENABLED =====



===== Running Task: Sentiment =====

Strategy: copro

Baseline Accuracy: 0.95



Iteration Depth: 1/3

Average Metric: 20 / 20 (100%)



Optimized Accuracy: 0.95

```



---



\## ⚙️ Installation



\### 1️⃣ Clone the repository



```bash

git clone https://github.com/khush-ahuja/prompt\_optimizer.git

cd prompt\_optimizer

```



\### 2️⃣ Create a virtual environment



```bash

python -m venv venv

venv\\Scripts\\activate

```



\### 3️⃣ Install dependencies



```bash

pip install -r requirements.txt

```



\### 4️⃣ Install and run Ollama



Download Ollama from:  

https://ollama.com



Pull a model:



```bash

ollama pull llama3:8b

```



Make sure Ollama is running before executing the framework.



---



\## ▶️ Run the Framework



```bash

python main.py

```



---



\## 📈 Experiment Logging



Each run logs:



\- Timestamp

\- Task name

\- Optimizer used

\- Baseline score

\- Optimized score

\- Improvement

\- Runtime

\- Dataset size



---



\## 🔬 Optimization Strategy



Currently implemented:



\- \*\*COPRO (DSPy)\*\*



Bootstrap was evaluated but disabled due to instability with structured JSON output from local LLMs.



---



\## 🎯 Future Improvements



\- Convergence tracking visualization

\- Token / cost telemetry

\- Harder benchmark datasets

\- Multi-model comparison

\- Failure case analysis

\- Prompt diff tracking



---



\## 🛠 Tech Stack



\- Python

\- DSPy

\- Ollama

\- YAML

\- JSON logging

\- Git + GitHub (SSH)



---



\## 📌 Author



Khush Ahuja  

GitHub: https://github.com/khush-ahuja



---



\## 📜 License



This project is for educational and research purposes.

