# AI Cloud Cost Monitoring

## 📌 Overview

Cloud costs can spiral out of control without proper monitoring. This project is an automated Python workflow designed for **Cloud Administrators** and **FinOps** engineers. It extracts cloud billing data, processes it, and uses a Large Language Model (LLM) to generate human-readable summaries and cost-saving recommendations.

## 🛠️ Tech Stack

- **Language:** Python
- **Cloud SDK:** AWS Boto3
- **AI Integration:** Groq API (OpenAI GPT-OSS-20B model)
- **Environment:** python-dotenv

## ⚙️ How It Works

1.  **Data Extraction:** Pulls simulated AWS billing data (JSON format) representing various services (EC2, S3, RDS, etc.).
2.  **Data Processing:** Parses the JSON to aggregate costs and identify which services are driving the highest spend.
3.  **AI Analysis:** Sends the summarized billing context to an LLM via the Groq API.
4.  **Output:** The AI generates a plain-English report explaining the anomalies and suggesting **FinOps** strategies to reduce costs.

## 📊 Example Output

```text
===========================================
🤖 AI COST OPTIMIZATION REPORT:
===========================================

**Spend Snapshot**
- EC2 Compute: $85.2 (59 %)
- RDS: $45.8 (32 %)
- S3: $12.5 (9 %)
- Lambda: $2.0 (1 %)

**Optimization Actions**
1. **Right-size and commit** – Review the 730-hour EC2 and RDS usage; shift to the most efficient instance family or size and pair with a 1-year all-upfront Savings Plan (or Reserved Instance) to lock in 30–60 % savings.
2. **S3 Lifecycle & tiering** – Move data older than 90 days to S3 Intelligent-Tiering or Glacier Deep Archive via automated lifecycle rules, keeping only hot data in Standard.

These steps target the largest cost drivers while preserving performance.
===========================================
```
