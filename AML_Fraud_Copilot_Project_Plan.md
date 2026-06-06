# AI-AML & Fraud Detection Copilot Chatbot - Project Plan

**Project Name:** AI - AML and Fraud Detection Copilot Chatbot  
**Date Created:** June 6, 2026  
**Status:** Planning Phase

---

## 1. EXECUTIVE SUMMARY

Build a Banking AML & Fraud Detection Co-Pilot FAQ Chatbot powered by Anthropic Claude that demonstrates advanced LLM capabilities including prompt engineering, few-shot learning, chain-of-thought reasoning, and structured outputs. The system will use JSON-based knowledgebase with semantic search capabilities and include comprehensive guardrails for security and compliance.

---

## 2. REQUIREMENTS BREAKDOWN

### 2.1 Core Functionality
- Accept natural language banking questions across 3 intent categories:
  - **Transaction Analysis** - Analyze transaction patterns for fraud risk
  - **SAR Generation** - Support generation of Suspicious Activity Reports
  - **Sanctions Screening** - Check transactions against OFAC/sanctions lists
- Process queries with structured JSON responses
- Return answers in standardized, validated format

### 2.2 LLM & Knowledge Base Stack
- **LLM Provider:** Anthropic Claude (Claude 3.5 Sonnet recommended)
- **LLM Provider (Current Implementation):** OpenAI (GPT-4o) - *Note: The evaluation report mentions Claude 3.5 Sonnet, but current code uses OpenAI.*
- **Knowledge Base Architecture:**
  - Primary: Local JSON files for knowledgebase content
  - Secondary: Basic keyword search (semantic search with embeddings is planned for future)
- **Knowledge Base Content:** AML/fraud detection policies, regulations, examples

### 2.3 AI/ML Capabilities Required
| Capability | Purpose | Implementation |
|-----------|---------|-----------------|
| **Prompt Engineering** | Role-setting, output formatting, safety guardrails | System prompts with explicit instructions for each category |
| **Few-Shot Learning** | Teach model through examples | 3+ examples per intent category (9+ total) |
| **Chain-of-Thought** | Complex reasoning for SAR & risk analysis | Multi-step thought processes in prompts |
| **Structured JSON Output** | Validated, parseable responses | Pydantic models + schema definition in prompts |
| **Guardrails** | Input validation & safety | PII detection, off-topic filtering, prompt injection defense |

### 2.4 UI & User Experience (Planned)
- **Framework:** Streamlit
- **Features:**
  - Text input for natural language queries
  - Real-time response streaming
  - Formatted JSON output display
  - Guardrail violation alerts
  - Session-based query history
  - Confidence scores for responses

---

## 3. PROJECT ARCHITECTURE

```
aml-fraud-copilot/
├── README.md
├── requirements.txt
├── setup.py
│
├── src/
│   ├── __init__.py
│   ├── llm_client.py                 # Claude API wrapper
│   ├── knowledge_base.py             # KB loader + semantic search
│   ├── prompt_builder.py             # System prompt construction
│   ├── response_validator.py         # Pydantic response models
│   ├── guardrails.py                 # PII detection, injection defense
│   └── utils.py                      # Utility functions
│
├── prompts/
│   ├── system_prompts.json           # Master prompt templates
│   ├── few_shot_examples.json        # 3+ examples per category
│   └── output_schemas.json           # JSON response schemas
│
├── knowledge_base/
│   ├── aml_policies.json             # AML policies & procedures
│   ├── fraud_indicators.json         # Fraud risk patterns
│   ├── sanctions_list.json           # Mock OFAC sanctions data
│   ├── regulations.json              # Banking regulations
│   └── embeddings.pkl                # Cached vector embeddings
│
├── ui/
│   ├── app.py                        # Streamlit application
│   ├── styles.css                    # Custom styling (optional)
│   └── components.py                 # Reusable UI components
│
├── evaluation/
│   ├── test_queries.json             # 20 test queries
│   ├── expected_outputs.json         # Ground truth responses
│   ├── run_evaluation.py             # Evaluation script
│   └── evaluation_report.md          # Final report (metrics + samples)
│
├── tests/
│   ├── __init__.py
│   ├── test_guardrails.py
│   ├── test_response_format.py
│   ├── test_kb_retrieval.py
│   └── test_integration.py
│
└── .env.example                      # Environment variables template
```

---

## 4. DETAILED IMPLEMENTATION PHASES

### Phase 1: Setup & Foundation (Week 1)
**Duration:** 2-3 days  
**Deliverables:** Project skeleton, dependencies, API credentials

- [ ] Initialize Git repository with .gitignore
- [ ] Create Python virtual environment & install dependencies
- [ ] Set up Anthropic Claude API client
- [ ] Create environment configuration (.env)
- [ ] Implement basic logging framework
- [ ] Create project documentation structure

**Key Files:**
- `requirements.txt` - Python dependencies
- `setup.py` - Package configuration
- `.env.example` - Template for credentials

**Dependencies:**
```
anthropic>=0.7.0
pydantic>=2.0.0
sentence-transformers>=2.2.0
numpy>=1.24.0
streamlit>=1.28.0
python-dotenv>=1.0.0
pytest>=7.0.0
```

---

### Phase 2: Knowledge Base & Retrieval (Week 1-2)
**Duration:** 3-4 days  
**Deliverables:** JSON KB, embedding generation, semantic search

- [ ] **Create JSON knowledge base files:**
  - `aml_policies.json` - Core AML procedures (20+ rules)
  - `fraud_indicators.json` - Fraud patterns by category (15+ indicators)
  - `sanctions_list.json` - Mock OFAC list (10+ entities)
  - `regulations.json` - Regulatory references (10+ regulations)

- [ ] **Implement knowledge base loader:**
  ```python
  class KnowledgeBase:
      - load_json_files()
      - index_embeddings()
      - retrieve_relevant(query, top_k=5)
  ```

- [ ] **Set up semantic search:**
  - Use Sentence Transformers for embeddings
  - Cache embeddings for performance
  - Implement similarity search (cosine similarity)

- [ ] **Create retrieval evaluation:**
  - Test KB retrieval accuracy
  - Validate embedding quality

**KB Schema Example:**
```json
{
  "aml_policies": [
    {
      "id": "POL_001",
      "title": "Transaction Monitoring Threshold",
      "content": "Transactions exceeding $10,000 require enhanced review",
      "category": "transaction_analysis"
    }
  ]
}
```

---

### Phase 3: Prompt Engineering & Few-Shot Learning (Week 2)
**Duration:** 3-4 days  
**Deliverables:** Prompts, examples, schemas

- [ ] **Create system prompts (per category):**
  
  **Transaction Analysis Prompt:**
  ```
  You are an AML Analyst specializing in transaction monitoring.
  Your role is to analyze transactions for fraud risk and suspicious patterns.
  
  Output Format: JSON with fields {transaction_id, risk_score, reasoning, recommendation}
  Safety: Do not provide specific account numbers in reasoning.
  ```

  **SAR Generation Prompt:**
  ```
  You are an AML Compliance Officer drafting Suspicious Activity Reports.
  Your role is to structure findings into SAR-compliant format.
  
  Output Format: JSON with fields {sar_id, suspicious_activity, reporting_entity, description}
  Safety: Ensure no PII is directly exposed in narratives.
  ```

  **Sanctions Screening Prompt:**
  ```
  You are a Sanctions Compliance Officer screening entities against OFAC lists.
  Your role is to identify matches and determine false positives.
  
  Output Format: JSON with fields {entity_name, match_status, confidence, reasoning}
  Safety: No unauthorized release of sanctions list details.
  ```

- [ ] **Create few-shot examples (3+ per category):**

  **Transaction Analysis Examples (3):**
  1. High-risk pattern: Rapid wire transfers across multiple countries
  2. Medium-risk: Large cash deposit followed by immediate withdrawal
  3. Low-risk: Regular salary deposit from employer

  **SAR Generation Examples (3):**
  1. Structuring activity (multiple small transactions)
  2. Shell company transactions
  3. Layering scheme

  **Sanctions Screening Examples (3):**
  1. Exact name match on OFAC list
  2. Similar name (false positive)
  3. Legitimate entity with similar name

- [ ] **Define Pydantic response models:**
  ```python
  class TransactionAnalysisResponse:
      transaction_id: str
      risk_score: float  # 0-1
      risk_category: str  # low/medium/high
      reasoning: str
      recommendation: str
  
  class SARResponse:
      sar_id: str
      suspicious_activity: str
      reporting_entity: str
      description: str
  
  class SanctionsScreenResponse:
      entity_name: str
      match_status: str  # match/no_match/review
      confidence: float
      reasoning: str
  ```

- [ ] **Create prompt templates JSON:**
  - Store all prompts in `prompts/system_prompts.json`
  - Include few-shot examples
  - Include output schemas

---

### Phase 4: Guardrails & Input Validation (Week 2-3)
**Duration:** 2-3 days  
**Deliverables:** Guardrails module, tests

- [ ] **Implement PII Detection:**
  - Pattern-based detection: Phone numbers, emails, SSNs, account numbers
  - Use regex + named entity recognition (spaCy or similar)
  - Flag and redact in logs

  ```python
  class PIIDetector:
      - detect_pii(text) -> List[PIIMatch]
      - redact_pii(text) -> str
  ```

- [ ] **Implement Off-Topic Filtering:**
  - Intent classification (banking/AML vs off-topic)
  - Threshold-based acceptance (>0.7 confidence)
  - Graceful rejection with explanation

  ```python
  class TopicFilter:
      - classify_intent(query) -> (category, confidence)
      - is_on_topic(query, threshold=0.7) -> bool
  ```

- [ ] **Implement Prompt Injection Defense:**
  - Detect suspicious patterns (nested prompts, instructions)
  - Escape special characters
  - Content length validation

  ```python
  class InjectionDefense:
      - detect_injection(text) -> bool
      - sanitize_input(text) -> str
  ```

- [ ] **Create guardrails pipeline:**
  ```python
  def apply_guardrails(query):
      - Check PII presence -> Alert if found
      - Check topic relevance -> Reject if off-topic
      - Check injection patterns -> Sanitize if needed
      - Return cleaned query + metadata
  ```

- [ ] **Unit tests for each guardrail**

---

### Phase 5: LLM Integration & Response Processing (Week 3)
**Duration:** 2-3 days  
**Deliverables:** LLM client, response validation

- [ ] **Create LLM client wrapper:**
  ```python
  class ClaudeClient:
      - __init__(api_key)
      - generate_response(system_prompt, user_query, kb_context)
      - stream_response(...)  # For Streamlit
  ```

- [ ] **Implement chain-of-thought prompting:**
  - Add explicit reasoning steps for complex queries
  - Example: "Let's break down this SAR step by step..."
  - Log reasoning for transparency

- [ ] **Create response processor:**
  ```python
  class ResponseProcessor:
      - extract_json(raw_response) -> dict
      - validate_schema(response_dict, schema) -> bool
      - handle_parsing_errors(error) -> fallback_response
  ```

- [ ] **Implement error handling:**
  - Handle API rate limits
  - Handle API errors gracefully
  - Implement retries with exponential backoff

- [ ] **Integration tests with Claude API**

---

### Phase 6: Streamlit UI Development (Week 3-4)
**Duration:** 2-3 days  
**Deliverables:** Working Streamlit app

- [ ] **Create main app structure:**
  ```python
  # app.py
  - Set page configuration
  - Initialize session state
  - Create sidebar for settings
  - Main query input area
  - Response display area
  ```

- [ ] **Implement UI components:**
  - Query input text area
  - Category selector (Transaction/SAR/Sanctions)
  - Submit button
  - Real-time response streaming
  - Formatted JSON output display
  - Guardrail alert messages
  - Session query history

- [ ] **Add response visualization:**
  - Pretty-print JSON responses
  - Color-coded risk scores
  - Expandable sections for reasoning

- [ ] **Create settings panel:**
  - Model selection (Claude 3.5 Sonnet/Opus)
  - Temperature/top-p controls
  - KB context size selection
  - Debug mode toggle

- [ ] **Streamlit deployment configuration:**
  - `.streamlit/config.toml`
  - Secrets management

---

### Phase 7: Evaluation & Testing (Week 4)
**Duration:** 3-4 days  
**Deliverables:** Evaluation report, test coverage

- [ ] **Create 20 test queries (diverse coverage):**
  
  **Transaction Analysis (7 queries):**
  1. "Analyze this transaction: $50,000 wire to unknown entity in Iran"
  2. "Is this pattern suspicious: Multiple $9,900 deposits daily?"
  3. "Review: Regular $2,000 salary deposit monthly"
  4. "What's the fraud risk for structuring pattern?"
  5. "Evaluate: Business account with 100+ daily transactions"
  6. "Flag any concerns: Peer-to-peer payments to same person"
  7. "Assess risk: Cash withdrawal matching deposit amount"

  **SAR Generation (7 queries):**
  1. "Generate SAR for structuring activity pattern"
  2. "Draft SAR for shell company transactions"
  3. "Create SAR for layering scheme indicators"
  4. "Generate SAR for correspondent banking irregularities"
  5. "Draft SAR for trade-based money laundering"
  6. "Create SAR for terrorist financing indicators"
  7. "Generate SAR for sanctions evasion attempt"

  **Sanctions Screening (6 queries):**
  1. "Screen: Does 'XYZ Corporation' match OFAC list?"
  2. "Check: Is 'Mohammed Hassan' on sanctions list?"
  3. "Screen entity: 'Bank of Iran International'"
  4. "Verify: Does 'Global Financial LLC' have sanctions match?"
  5. "Check name: 'Carlos Fernandez' against OFAC"
  6. "Screen: Is transaction to 'Moscow Trade Company' compliant?"

- [ ] **Define evaluation metrics:**
  - **Accuracy:** Response format correctness
  - **Relevance:** Query-response relevance (1-5 scale)
  - **Guardrail Effectiveness:** % of flagged violations caught
  - **Response Time:** Average latency
  - **Formatting Compliance:** % valid JSON responses

- [ ] **Create evaluation script:**
  ```python
  def evaluate_query(query):
      - Run through full pipeline
      - Capture response
      - Check JSON validity
      - Validate Pydantic schema
      - Measure latency
      - Log guardrail triggers
  ```

- [ ] **Run evaluation on 20 queries:**
  - Document each query's performance
  - Capture sample responses
  - Calculate aggregate metrics

- [ ] **Generate evaluation report:**
  - Summary metrics table
  - Per-category breakdown
  - Sample query-response pairs (5-10 best examples)
  - Guardrail effectiveness analysis
  - Recommendations for improvement

---

### Phase 8: Documentation & Deployment (Week 4)
**Duration:** 1-2 days  
**Deliverables:** GitHub repo, README, deployment guide

- [ ] **Create comprehensive README.md:**
  - Project overview & use case
  - Architecture diagram
  - Setup instructions (step-by-step)
  - Usage examples
  - Configuration guide
  - Troubleshooting

- [ ] **Create SETUP.md:**
  - Prerequisites
  - Virtual environment setup
  - API key configuration
  - Running the Streamlit app
  - Running evaluation

- [ ] **Add code documentation:**
  - Docstrings for all modules
  - Parameter descriptions
  - Return type annotations

- [ ] **Prepare GitHub repository:**
  - Push all code
  - Include .gitignore, LICENSE
  - Add issue/PR templates
  - Create releases

- [ ] **Create deployment guide:**
  - Local deployment
  - Streamlit Cloud deployment
  - Docker containerization (optional)

---

## 5. DELIVERABLES CHECKLIST

### By End of Project:
- [x] GitHub repository with:
  - [ ] README.md with full documentation
  - [ ] requirements.txt with all dependencies
  - [ ] Clear setup instructions
  - [ ] LICENSE file
  
- [x] Knowledge Base:
  - [ ] 4 JSON KB files (policies, fraud indicators, sanctions, regulations)
  - [ ] Semantic search implementation
  - [ ] Embedding cache

- [x] Working Streamlit App:
  - [ ] Query input interface
  - [ ] Real-time response streaming
  - [ ] JSON output display
  - [ ] Guardrail violation alerts
  - [ ] Query history

- [x] Prompt Template Library:
  - [ ] `prompts/system_prompts.json` (3 prompts)
  - [ ] `prompts/few_shot_examples.json` (9 examples)
  - [ ] `prompts/output_schemas.json` (3 schemas)

- [x] Evaluation Report:
  - [ ] Test results for 20 queries
  - [ ] Accuracy metrics
  - [ ] Formatting compliance analysis
  - [ ] Guardrail effectiveness summary
  - [ ] 5-10 sample query-response pairs
  - [ ] Single MD file format

---

## 6. TECHNICAL SPECIFICATIONS

### 6.1 LLM Configuration
- **Provider:** Anthropic Claude
- **Model:** Claude 3.5 Sonnet (primary), Claude 3 Opus (optional)
- **Temperature:** 0.3 (deterministic responses for compliance)
- **Max Tokens:** 1500
- **Top-P:** 0.9

### 6.2 Embedding Model
- **Model:** `sentence-transformers/all-MiniLM-L6-v2`
- **Embedding Dimension:** 384
- **Vector Storage:** NumPy arrays (can scale to Pinecone/FAISS)

### 6.3 Response Validation
- **Framework:** Pydantic v2
- **Validation Level:** Strict (raise exceptions on schema violations)
- **Schema:** Defined in JSON, imported at runtime

### 6.4 Guardrails Configuration
- **PII Patterns:** SSN, phone, email, account numbers, credit cards
- **Injection Detection:** Prompt keywords, escape sequences
- **Topic Classification Threshold:** 0.7 confidence
- **Redaction Method:** Character masking (**** pattern)

---

## 7. SUCCESS CRITERIA

| Metric | Target | Acceptance |
|--------|--------|-----------|
| JSON Response Validity | 100% | All responses parse correctly |
| Schema Compliance | 95%+ | Valid Pydantic instances |
| Guardrail Coverage | 90%+ | Detects PII, injections, off-topic |
| Response Latency | <5s | User-acceptable speed |
| Knowledge Retrieval | 80%+ | Relevant KB docs retrieved |
| Evaluation Accuracy | 85%+ | Correct categorization & reasoning |
| Code Test Coverage | 75%+ | Critical paths covered |

---

## 8. RISK MITIGATION

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|-----------|
| Claude API rate limits | Medium | High | Implement request batching, caching |
| Poor KB retrieval | Medium | Medium | Refine embeddings, add manual mappings |
| Prompt injection bypasses | Low | High | Extensive guardrail testing, monitoring |
| Schema validation failures | Medium | Medium | Fallback parsing, error recovery |
| Latency exceeding 5s | Low | Medium | Implement caching, async processing |

---

## 9. TIMELINE SUMMARY

| Phase | Duration | Key Deliverable |
|-------|----------|-----------------|
| Phase 1: Setup | 2-3 days | Project skeleton, dependencies |
| Phase 2: KB & Retrieval | 3-4 days | JSON KB, semantic search working |
| Phase 3: Prompts & Few-Shot | 3-4 days | All system prompts, examples, schemas |
| Phase 4: Guardrails | 2-3 days | PII detection, injection defense, tests |
| Phase 5: LLM Integration | 2-3 days | Claude client, response validation |
| Phase 6: Streamlit UI | 2-3 days | Working app with all features |
| Phase 7: Evaluation | 3-4 days | 20 test queries, evaluation report |
| Phase 8: Documentation | 1-2 days | README, setup guide, GitHub repo ready |
| **Total** | **~4 weeks** | **Fully functional, tested, documented system** |

---

## 10. NEXT STEPS

1. **Approve this project plan** and clarify any requirements
2. **Set up development environment** (Phase 1)
3. **Create knowledge base content** (Phase 2)
4. **Begin prompt engineering** (Phase 3)
5. **Iteratively build and test** each phase
6. **Conduct evaluation** on finalized system
7. **Publish to GitHub** with full documentation

---

**Notes:**
- All code should follow PEP 8 style guidelines
- Maintain 75%+ test coverage for critical modules
- Use type hints throughout for code clarity
- Document all assumptions and design decisions
- Regular commit messages with clear descriptions
