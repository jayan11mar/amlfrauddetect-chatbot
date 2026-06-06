# 🛡️ AML & Fraud Detection Copilot

An AI-powered banking assistant designed to assist compliance officers in analyzing transaction patterns, generating Suspicious Activity Reports (SARs), and performing sanctions screening. This tool leverages LLMs with RAG (Retrieval-Augmented Generation), chain-of-thought reasoning, and strict schema validation.

## 🚀 Features
- **Transaction Analysis:** Identify "structuring," "smurfing," and high-risk transfer patterns.
- **SAR Generation:** Draft professional, regulatory-compliant narratives for suspicious activities.
- **Sanctions Screening:** Compare entities against OFAC/sanctions lists with intelligent false-positive logic.
- **Safety Guardrails:** Integrated PII detection, prompt injection defense, and off-topic filtering.
- **Structured Outputs:** All AI responses are validated against Pydantic models for downstream integration.

## 🏗️ Architecture
The system is built with a modular Python backend and a Streamlit frontend:
- **Knowledge Base:** Local JSON-based policy and indicator repository.
- **LLM Client:** OpenAI integration (GPT-4o) with streaming support.
- **Guardrails:** Multi-layer input validation and sanitization.
- **Response Processor:** Extraction and Pydantic validation of JSON outputs.

## 🛠️ Setup Instructions

### Prerequisites
- Python 3.9 or higher
- An OpenAI API Key

### Installation
1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd amlfrauddetection_chatbot
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment Variables:**
   Create a `.env` file in the root directory:
   ```env
   OPENAI_API_KEY=your_api_key_here
   OPENAI_MODEL=gpt-4o
   ```

## 🚦 Running the Application
Start the Streamlit interface:
```bash
streamlit run app.py
```

## 🧪 Evaluation
The system has been tested against 20 standardized banking queries. See `evaluation_report.md` for detailed KPIs and performance metrics.