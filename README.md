# Multi-Agent Fraud Investigation & Explainability Platform

## Overview

A production-style fraud detection platform built using FastAPI, LangGraph, Machine Learning, Explainable AI, and Multi-Agent Architecture.

The system investigates financial transactions using multiple specialized agents and produces an explainable fraud decision, audit logs, and investigation reports.

---

## Architecture

Transaction Input

↓

FastAPI API

↓

LangGraph Orchestrator

↓

Transaction Agent

Behavioral Agent

Device Agent

Geo Agent

Graph Agent

ML Model Agent

↓

Decision Engine

↓

ML Explainability Agent

↓

Compliance Agent

↓

Action Agent

↓

SQLite Audit Logs

↓

PDF Investigation Report

---

## Features

* Real-time Fraud Investigation
* Parallel Multi-Agent Workflow
* LangGraph Orchestration
* Random Forest Fraud Detection Model
* ML Explainability Layer
* Graph-based Fraud Detection
* Compliance Validation
* Fraud Action Recommendation
* SQLite Audit Logging
* PDF Investigation Report Generation
* Swagger API Documentation

---

## Agents

### Transaction Agent

Detects:

* Large transaction amount
* High transaction velocity
* Unusual transaction time

### Behavioral Agent

Detects:

* Spending behavior anomalies
* Customer activity anomalies

### Device Agent

Detects:

* New devices
* Suspicious devices

### Geo Agent

Detects:

* Country/IP mismatch
* High-risk geographies

### Graph Agent

Detects:

* Shared devices
* Fraud rings
* Suspicious customer-device relationships

### ML Model Agent

Random Forest model trained on transaction history.

### ML Explainability Agent

Explains why the ML model classified a transaction as fraudulent.

### Compliance Agent

Validates:

* Risk score exists
* Decision exists
* Explanation exists

### Action Agent

Recommends:

* Approve
* Manual Review
* Block Transaction

---

## API Endpoints

### Health Check

GET /

### Rule-Based Investigation

POST /investigate

### LangGraph Investigation

POST /investigate-langgraph

### Audit Logs

GET /audit-logs

---

## Sample Request

```json
{
  "transaction_id": "TXN999",
  "customer_id": "CUST999",
  "amount": 75000,
  "merchant": "Fuel Station",
  "country": "India",
  "city": "Mumbai",
  "device": "Android",
  "device_id": "DVC999",
  "ip_country": "Nigeria",
  "hour": 2,
  "is_new_device": true,
  "past_24h_txn_count": 18,
  "avg_customer_amount": 5000
}
```

## Sample Output

```json
{
  "decision": "BLOCK",
  "risk_score": 0.93,
  "workflow_type": "Parallel LangGraph Multi-Agent Workflow"
}
```

## Technology Stack

* Python
* FastAPI
* LangGraph
* Scikit-learn
* Random Forest
* SQLite
* ReportLab
* Pandas

## Future Enhancements

* Neo4j Integration
* Kafka Streaming
* Streamlit Dashboard
* Docker Deployment
* AWS Deployment
* LLM Investigator Agent

## Author

Avinash Kumar Yadav

Data Scientist | GenAI | Agentic AI | Machine Learning
