# Agentic AI Data Analyst

An AI-powered data analysis platform that allows users to upload CSV datasets and interact with them using natural language. The system leverages a local LLM (Phi-3 via Ollama) to understand user queries, generate Pandas-based analysis workflows, execute them safely, visualize results, and store query history in Supabase.

---

## Problem Statement

Organizations and individuals often possess large datasets but lack the technical skills required to analyze them using SQL, Python, Excel formulas, or BI tools. Extracting meaningful insights typically requires a dedicated data analyst, creating delays and increasing dependency on technical teams.

---

## Solution

This project provides an AI-powered Data Analyst capable of:

* Understanding uploaded CSV datasets dynamically
* Interpreting natural language questions
* Generating executable Pandas analysis code
* Performing data analysis automatically
* Creating visual insights
* Maintaining query history using Supabase

Users can simply upload a dataset and ask questions in plain English without writing any code.

---

## Features

* Natural Language Data Analysis
* Dynamic Dataset Schema Understanding
* AI-Generated Pandas Workflows
* Secure Code Validation & Execution
* Interactive Data Visualizations
* Query History Storage
* Local LLM Inference using Ollama
* Multi-Dataset Support
* Streamlit-Based User Interface

---

## System Architecture

User Query
↓
Streamlit Interface
↓
Phi-3 (Ollama)
↓
Code Generation
↓
Code Validation
↓
Pandas Execution Engine
↓
Results & Visualizations
↓
Supabase Query History

---

## Tech Stack

### AI & LLM

* Ollama
* Phi-3 Mini
* Prompt Engineering

### Data Processing

* Pandas
* NumPy

### Frontend

* Streamlit

### Database

* Supabase

### Visualization

* Matplotlib

### Programming Language

* Python

---

## Project Workflow

### Step 1: Upload Dataset

Users upload any CSV dataset.

Examples:

* Sales Dataset
* Netflix Dataset
* Superstore Dataset
* Customer Dataset

### Step 2: Ask Questions

Examples:

* What are total sales?
* Which region has the highest profit?
* Show top 5 products by sales.
* Show monthly sales trend.

### Step 3: AI Understands Dataset

The system automatically examines:

* Column Names
* Data Types
* Sample Records

### Step 4: Generate Analysis Logic

The LLM converts natural language questions into executable Pandas code.

### Step 5: Execute Analysis

Generated code is validated and executed against the dataset.

### Step 6: Generate Insights

Results are displayed to the user along with visualizations.

### Step 7: Save History

Queries and results are stored in Supabase for future reference.

---

## Example Queries

### Sales Analytics

* What are total sales?
* What is the total profit?
* Show sales by region.
* Show profit by category.
* Which region is the least profitable?

### Product Analytics

* Top 10 products by sales.
* Which sub-category generates the highest profit?

### Trend Analysis

* Show monthly sales trend.
* Show yearly profit trend.

### Dataset Exploration

* How many rows are there?
* What are the column names?
* Show summary statistics.

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/Agentic-AI-Data-Analyst.git
cd Agentic-AI-Data-Analyst
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file.

```env
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_anon_key
```

---

## Run Ollama

Start Ollama:

```bash
ollama serve
```

Pull model:

```bash
ollama pull phi3:mini
```

Verify:

```bash
ollama run phi3:mini
```

---

## Run Application

```bash
streamlit run app.py
```

---

## Repository Structure

```text
agentic-ai-data-analyst/
│
├── app.py
├── agent.py
├── supabase_client.py
├── requirements.txt
├── .env.example
│
├── screenshots/
│
├── datasets/
│
└── README.md
```

---

## Skills Demonstrated

### Artificial Intelligence

* Agentic AI Systems
* Local LLM Deployment
* Prompt Engineering
* Natural Language Interfaces

### Data Analytics

* Pandas
* Data Processing
* Exploratory Data Analysis
* Business Intelligence

### Backend Development

* Python
* API Integration
* Secure Code Execution

### Database Management

* Supabase
* Query Persistence
* CRUD Operations

### Frontend Development

* Streamlit
* Interactive Dashboards

---

## Future Improvements

* Multi-Agent Architecture
* Automatic Insight Generation
* Advanced Chart Recommendations
* SQL Database Support
* PDF Report Generation
* Dashboard Generation from Natural Language
* RAG-based Dataset Documentation Support

---

## Author

Apurva Deshpande

Final Year Electronics & Telecommunication Engineering Graduate

Passionate about AI, LLM Applications, Data Analytics, and Agentic AI Systems.

---
