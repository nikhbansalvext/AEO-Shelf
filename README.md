# AI Shelf — AEO Benchmarking Assistant

AI Shelf is an **AI Engine Optimization (AEO) benchmarking tool** that evaluates how a client's products are represented in AI-generated shopping recommendations.

The application sends predefined shopping-intent prompts to multiple AI models through **Amazon Bedrock**, collects their product recommendations, and evaluates whether the client's product appears in those recommendations.

Currently, the project uses:

* **OpenAI GPT OSS**
* **Google Gemma**
* **Amazon Bedrock**
* **Python**
* **Flask**
* **HTML/CSS/JavaScript**
* **JSON-based query catalogs**
* **Excel output for benchmark results**

---

## What is AEO?

**AI Engine Optimization (AEO)** focuses on improving the visibility of products, brands, and businesses in AI-generated answers.

Traditional search engine optimization (SEO) focuses primarily on ranking webpages in search engines.

AEO instead asks questions such as:

> "What are the best flagship smartphones with the fastest charging?"

and evaluates whether an AI model recommends the client's product.

AI Shelf automates this process across multiple predefined shopping intents and AI models.

---

# Features

### AI Model Benchmarking

The application queries multiple AI models using the same prompts.

Currently supported:

* OpenAI GPT OSS
* Google Gemma

Both models are accessed through Amazon Bedrock.

---

### Query Catalogs

Shopping queries are organized into category-specific JSON files.

Example:

```text
catalog/
├── laptops.json
├── flagship_smartphones.json
├── premium_headphones.json
├── smartwatches_budget.json
└── test.json
```

Each catalog contains predefined shopping intents and prompts.

Example:

```json
{
    "queries": [
        {
            "intent": "Fast_charging",
            "prompt": "What are the top 10 flagship smartphones with the fastest charging technology?"
        }
    ]
}
```

---

### Product/Brand Visibility Detection

The application analyzes the recommendations returned by the AI models and determines whether the client's product (or client brand, depending on the ask) was recommended.

The benchmark can record information such as:

* Client brand
* Client product
* AI model
* Intent
* Prompt
* Recommendation rank
* Recommended products
* Model status

---

### Excel Export

Benchmark results are exported to an Excel file for further analysis.

The output can contain information such as:

| Category             | Client Brand | Client Product | Intent        | GPT Status | Gemma Status | Rank |
| -------------------- | ------------ | -------------- | ------------- | ---------- | ------------ | ---- |
| Flagship Smartphones | Redmi        | Redmi K60 Pro  | Fast Charging | GREEN      | RED          | 8    |

---

### Web Interface

AI Shelf provides a simple web interface where the user can:

1. Select a product category
2. Enter the client brand
3. Enter the client product
4. Run the benchmark
5. View the generated results

The application displays a loading state while the AI models are being queried.

---

# Project Architecture

```text
                         ┌──────────────────────┐
                         │      Web Browser     │
                         │      index.html      │
                         └──────────┬───────────┘
                                    │
                                    │ POST /run
                                    ▼
                         ┌──────────────────────┐
                         │       Flask App      │
                         │       app.py         │
                         └──────────┬───────────┘
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │    Pipeline Engine   │
                         │      main.py         │
                         └──────────┬───────────┘
                                    │
                       ┌────────────┴────────────┐
                       │                         │
                       ▼                         ▼
                ┌──────────────┐          ┌──────────────┐
                │ Query Catalog│          │ Amazon       │
                │   JSON       │          │ Bedrock      │
                └──────────────┘          └──────┬───────┘
                                                 │
                                    ┌────────────┴────────────┐
                                    │                         │
                                    ▼                         ▼
                              GPT OSS                    Google Gemma
                                    │                         │
                                    └────────────┬────────────┘
                                                 │
                                                 ▼
                                      ┌────────────────────┐
                                      │ Recommendation     │
                                      │ Processing         │
                                      └─────────┬──────────┘
                                                │
                                                ▼
                                      ┌────────────────────┐
                                      │ Excel / Results    │
                                      └────────────────────┘
```

---

---

# Installation

## 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
```

Move into the project directory:

```bash
cd AI-shelf-Desktop
```

---

## 2. Create a virtual environment

Windows:

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

For PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

---

## 3. Install dependencies

If a `requirements.txt` file is available:

```bash
pip install -r requirements.txt
```

Otherwise, install the required packages:

```bash
pip install flask boto3 python-dotenv pandas openpyxl
```

---

# AWS Bedrock Setup

AI Shelf uses **Amazon Bedrock** to access the AI models.

You need an AWS account with the appropriate Amazon Bedrock permissions and model access.

Configure the required credentials before running the application.

---

## 4. Create the `.env` file

Create a file named:

```text
.env
```

in the project root.

Example:

```env
AWS_REGION=region-name

AWS_ACCESS_KEY_ID=YOUR_AWS_ACCESS_KEY
AWS_SECRET_ACCESS_KEY=YOUR_AWS_SECRET_KEY

GPT_MODEL_ID=openai-gpt-model
GEMMA_MODEL_ID=google-gemma-model
```

Replace the placeholder credentials with your own AWS credentials.

**Never commit the `.env` file to GitHub.**

---

# Environment Variables

| Variable                | Description                        |
| ----------------------- | ---------------------------------- |
| `AWS_REGION`            | AWS region used for Amazon Bedrock |
| `AWS_ACCESS_KEY_ID`     | AWS access key                     |
| `AWS_SECRET_ACCESS_KEY` | AWS secret access key              |
| `GPT_MODEL_ID`          | GPT OSS Bedrock model ID           |
| `GEMMA_MODEL_ID`        | Google Gemma Bedrock model ID      |

---

# Protecting Credentials

Make sure `.gitignore` contains:

```gitignore
.env
__pycache__/
*.pyc
venv/
.venv/
```

This prevents your AWS credentials from being accidentally committed.

**Do not put AWS credentials directly inside Python source files.**

---

# Query Catalogs

Query catalogs are stored in:

```text
catalog/
```

Each JSON file represents a product category.

For example:

```text
catalog/
├── laptops.json
├── flagship_smartphones.json
└── premium_headphones.json
```

The filename is used by the application to determine which query catalog to load.

For example:

```text
flagship_smartphones.json
```

is loaded when the user selects:

```text
Flagship Smartphones
```

---

## Catalog Format

A catalog contains a list of queries:

```json
{
    "queries": [
        {
            "intent": "Fast_charging",
            "prompt": "What are the top 10 flagship smartphones with the fastest charging technology?"
        },
        {
            "intent": "Camera",
            "prompt": "What are the best flagship smartphones for mobile photography?"
        }
    ]
}
```

Each query contains:

### `intent`

Identifies the shopping intent being evaluated.

Example:

```text
Fast_charging
Camera
Battery
Gaming
Display
```

### `prompt`

The actual question sent to the AI models.

---

# Running the Application

Start the Flask application:

```bash
python app.py
```

The terminal should display a local address such as:

```text
http://127.0.0.1:5000
```

Open that address in your browser.

---

# Running a Benchmark

From the web interface:

### 1. Select Category

Example:

```text
Flagship Smartphones
```

This maps to:

```text
catalog/flagship_smartphones.json
```

### 2. Enter Client Brand

Example:

```text
Redmi
```

### 3. Enter Client Product

Example:

```text
Redmi K60 Pro
```

### 4. Click

```text
Run Queries
```

The application will:

1. Load the selected query catalog.
2. Iterate through each query.
3. Send the prompt to GPT OSS.
4. Send the same prompt to Google Gemma.
5. Parse the model responses.
6. Extract recommended products.
7. Determine product visibility.
8. Store the benchmark results.
9. Export the results.
10. Display the results in the web interface.

---

# Benchmark Flow

```text
User Input
    │
    ├── Category
    ├── Client Brand
    └── Client Product
            │
            ▼
      Query Catalog
            │
            ▼
       Query Loop
            │
       ┌────┴────┐
       ▼         ▼
    GPT OSS    Gemma
       │         │
       ▼         ▼
   Parse JSON  Parse JSON
       │         │
       └────┬────┘
            ▼
     Recommendation
        Analysis
            │
            ▼
      Status + Rank
            │
            ▼
       Excel Export
            │
            ▼
       Results Page
```

---

# Output Status

The application uses model status to indicate whether the client product was found in the model's recommendations.

```text
GREEN
```

Indicates that the client product was found.

```text
RED
```

Indicates that the client product was not found.

The recommendation rank can also be recorded when the product is found.

---

# Development Notes

This project is currently a **Proof of Concept (POC)**.

The primary goals are:

* Validate AEO benchmarking methodology
* Compare recommendations across AI models
* Experiment with shopping-intent query catalogs
* Measure product/brand visibility
* Build a foundation for automated AEO analysis

The architecture can later be expanded to support:

* Additional AI models
* More product categories
* Larger query catalogs
* Historical benchmark tracking
* Automated reporting
* Brand-level visibility metrics
* Product-level visibility scores
* Competitor analysis
* Dashboard visualizations
* Scheduled benchmarking
* More sophisticated recommendation matching

---

# Troubleshooting

## `ModuleNotFoundError`

Install the required dependency:

```bash
pip install <package-name>
```

Or install everything from:

```bash
pip install -r requirements.txt
```

---

## AWS Authentication Error

Check:

* AWS credentials
* AWS region
* Bedrock permissions
* Model access
* Model ID

Also verify that the `.env` file is located in the project root.

---

## Catalog Not Found

Make sure the selected catalog exists:

```text
catalog/<catalog-name>.json
```

For example:

```text
catalog/flagship_smartphones.json
```

---

## Model Response Parsing Error

The model response must be converted into the expected JSON recommendation structure before recommendation extraction.

Check:

```text
models/
```

and the response parsing logic in `main.py`.

---

## License

This project is currently a private/prototype project.

Add an appropriate license before making the repository public.

```
```
