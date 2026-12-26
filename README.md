<div align="center">

# 🌐 DocTranslate Enterprise

### A Privacy-Aware Document Translation Platform with Intelligent Terminology Control and Workflow Analytics

**Sensitive data masking · Format-aware translation · Custom glossaries · Role-based workflows · Audit and analytics**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![spaCy](https://img.shields.io/badge/spaCy-09A3D5?style=for-the-badge&logo=spacy&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)

![Translation](https://img.shields.io/badge/Translation-English%20%E2%86%94%20Spanish-2563EB?style=flat-square)
![Privacy](https://img.shields.io/badge/Privacy-PII%20masking-16803C?style=flat-square)
![Workflow](https://img.shields.io/badge/Workflow-Single%20%7C%20Batch-7C3AED?style=flat-square)
![Deployment](https://img.shields.io/badge/Deployment-Railway-0284C7?style=flat-square&logo=railway)

[Overview](#-overview) · [Architecture](#-system-architecture) · [Capabilities](#-core-capabilities) · [Dashboard](#-enterprise-dashboard) · [Quick start](#-quick-start) · [Evidence](#-verification-and-evidence) · [Documentation](#-documentation)

**[🚀 Live Demo — Hosted on Railway](https://doctranslator-production-3636f4b9.up.railway.app/)**

</div>

---

## 🎯 Overview

**DocTranslate Enterprise** is a Flask-based, AI-assisted document translation application designed to reduce repetitive translation work while helping protect sensitive information and maintain consistent business terminology. Developed during an internship, it integrates an external machine translation engine with a local preprocessing pipeline, document reconstruction, MySQL persistence and an administrative dashboard.

Sending an entire business document directly to a translation engine can expose personal information, alter product names or terminology, and lose useful structure. DocTranslate addresses these problems by identifying selected sensitive values and protected terms, replacing them with placeholders before translation, then restoring them while constructing the translated output.

The current implementation supports **English ↔ Spanish** and is intended as an engineering demonstration of privacy-aware translation workflows, not a certified privacy or compliance platform.

| Engineering challenge | DocTranslate's approach |
| :--- | :--- |
| Sensitive details sent to a translation provider | Regex-based PII detection, custom mask terms and optional spaCy entity recognition |
| Inconsistent business terminology | Direction-aware glossary rules and Do Not Translate terms |
| Loss of document structure | Format-specific parsing and reconstruction for supported files |
| Repetitive multi-file workflows | Background batch jobs, progress tracking and ZIP downloads |
| Limited visibility into translation usage | MySQL translation records, daily summaries and administrative analytics |
| Uncontrolled user access | Session-based authentication, administrative route guards and audit trails |

## 🏗️ System Architecture

```mermaid
flowchart TD
    U[User or administrator] --> UI[Flask web interface]
    UI --> A[Session and role checks]
    A --> I{Translation input}
    I -->|Pasted text| P[Text preprocessing]
    I -->|Single document| F[Format-specific extraction]
    I -->|Batch files| B[Background batch job]
    B --> F
    F --> P
    P --> D[Protect Do Not Translate terms]
    D --> G[Apply custom glossary rules]
    G --> M[Mask selected PII and entities]
    M --> T[Google Translator via deep-translator]
    T --> R[Restore protected placeholders]
    R --> O[Text output or reconstructed file]
    O --> UI
    A --> DB[(MySQL)]
    DB --> G
    DB --> D
    O --> H[Translation history and analytics]
    H --> DB
    B --> DB
    DB --> ADM[Administrative dashboard and reports]
    ADM --> UI
    classDef ingress fill:#0f766e,color:#fff,stroke:#5eead4
    classDef privacy fill:#6d28d9,color:#fff,stroke:#c4b5fd
    classDef translation fill:#1d4ed8,color:#fff,stroke:#93c5fd
    classDef storage fill:#92400e,color:#fff,stroke:#fbbf24
    class U,UI,A,I,F,B ingress
    class P,D,G,M privacy
    class T,R,O translation
    class DB,H,ADM storage
```

> [!IMPORTANT]
> The translation engine is external; the local masking pipeline is designed to reduce exposure, not guarantee complete anonymization. Restored output can contain the original sensitive values.

## ⚙️ Core Capabilities

### 01 · Privacy-aware translation pipeline

The translation service combines deterministic regular expressions with optional spaCy named-entity recognition (organization and product entities). It also accepts configured custom mask words. Recognized values are replaced with placeholders, converted to translation-resistant tokens, and restored after the external engine returns its result.

| Protection mechanism | Examples |
| :--- | :--- |
| Personal identifiers | Recognized email addresses, phone numbers and selected ID patterns |
| Sensitive values | Recognized salary patterns and selected name patterns |
| Entity recognition | Organization and product names, when the spaCy model is available |
| Custom masking | Business-specific words configured locally or supplied to the pipeline |

```mermaid
sequenceDiagram
    participant U as User
    participant P as Local preprocessing
    participant T as External translator
    participant R as Local restoration
    U->>P: Contact demo@example.com
    P->>P: Map email to protected placeholder
    P->>T: Contact XPHX0XPHX
    T-->>R: Contacte a XPHX0XPHX
    R->>R: Restore original email
    R-->>U: Contacte a demo@example.com
```

*Illustrative synthetic example; exact translation wording depends on the provider.*

[Translation pipeline source →](services/translatorr.py)

### 02 · Format-aware document translation

The document service extracts translatable content, applies the same protection and translation pipeline, and writes the output in a matching file format where implemented.

| Format | Processing strategy |
| :--- | :--- |
| TXT | Translate text and write UTF-8 output |
| CSV | Translate non-empty cells and preserve row/column organization |
| DOCX | Translate paragraphs and tables; distribute text across existing formatting runs |
| XLSX | Translate worksheet cells while retaining workbook structure |
| PDF | Extract text; rebuild translated PDF or attempt position-aware overlay with PyMuPDF |

The upload allowlist also accepts legacy XLS, but the current file handler does not implement dedicated XLS translation. Use XLSX instead. PDF layout fidelity, scanned pages and spreadsheet formulas need manual review; original formatting is not guaranteed in every case.

[Document handling source →](services/filehandler.py)

### 03 · Custom glossary and protected terminology

Glossary rules map source terms to preferred target terms for a given language direction. A separate Do Not Translate list protects selected words from translation. Longer terms are matched first to reduce overlapping substitutions.

| Input | Configured rule | Intended output |
| :--- | :--- | :--- |
| Cloud Platform | Do Not Translate | Cloud Platform |
| Customer support | Glossary mapping | Atención al cliente |
| Business-specific identifier | Custom mask | Original identifier restored |

The pipeline protects DNT terms first, applies glossary substitutions through placeholders, then masks PII before external translation.

[Glossary source →](services/glossary.py)

### 04 · Single and bulk translation workflows

Users can submit text, upload one document or process a batch. The batch implementation uses background execution, tracks job status and processed-file counts in MySQL, and produces a downloadable ZIP archive.

```mermaid
flowchart LR
    A[Upload batch] --> B[Create job record]
    B --> C[Process each file]
    C --> D[Update progress]
    D --> E{Files remaining?}
    E -->|Yes| C
    E -->|No| F[Prepare ZIP]
    F --> G[Download results]
```

Background execution improves workflow convenience; it is not a distributed durable job queue and interrupted jobs may require manual recovery.

### 05 · Translation history and quality indicators

Translation records capture language direction, file metadata, word counts, processing duration, status, engine and translated output. The text pipeline provides masking counts, terminology flags and heuristic quality indicators for review.

Quality scores are rule-based indicators, not independently measured translation accuracy or calibrated ML confidence. Provider failure paths can return original text, so important translations must be reviewed before use.

### 06 · Session-based authentication and administrative control

The application implements login, password hashing, session handling, account recovery and separate administrative checks. Administrative workflows include account management, role changes, glossary and protected-term management, application settings and audit/report access.

The configured session lifetime is five minutes, and an application restart invalidates previous cookies. This is an implementation detail, not evidence of a completed security audit.

### 07 · Audit trails, reporting and retention

The MySQL-backed audit service records application actions and login events. Administrators can filter and export audit records; analytics exports include CSV and PDF capabilities. Daily summaries and a translation archive support longer-term reporting and retention workflows.

[Audit service source →](services/audit_service.py)

## 🖥️ Enterprise Dashboard

| Workspace | What it provides |
| :--- | :--- |
| Translation | Text and single-document translation, language selection, output and review |
| Bulk jobs | Multi-file submission, progress and ZIP download |
| Glossary | Custom terminology mappings and protected words |
| History | Translation records and processing metadata |
| Analytics | Usage KPIs, language-pair activity, processing-time views and exports |
| Administration | Users, roles, settings, login activity and audit records |

Some analytics endpoints include demonstration fallback values. Dashboard figures should not be interpreted as verified production usage or benchmark results.

**[Explore the live application →](https://doctranslator-production-3636f4b9.up.railway.app/)** (sign-in may be required) · [User manual →](USER_MANUAL.md)

## 🧰 Technology Stack

| Layer | Technologies | Responsibility |
| :--- | :--- | :--- |
| Web application | Python, Flask, Jinja templates | Routes, authentication and server-rendered UI |
| Presentation | HTML, CSS, JavaScript | Forms, interactive workflow and dashboards |
| Data persistence | MySQL, PyMySQL | Users, history, glossary, job state and audits |
| Translation | deep-translator, Google Translator | External machine translation |
| Privacy preprocessing | Python regex, optional spaCy | Pattern-based masking and entity recognition |
| Document processing | python-docx, openpyxl, pypdf, ReportLab, optional PyMuPDF | Extraction, reconstruction and reporting |
| Hosting | Railway | Hosted application demo |

## 🚀 Quick Start

### Prerequisites

- Git, Python and a running MySQL server.
- A MySQL account with permissions to initialize a separate development database.
- Internet connectivity for the external translation provider.

### Local installation (Windows PowerShell)

```powershell
git clone https://github.com/Barath6860/DocTranslator.git
cd DocTranslator
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirement.txt
```

The repository uses the singular filename `requirement.txt`. If optional features are missing from the installed environment, install their corresponding packages and model as required; for spaCy entity recognition, use:

```powershell
python -m pip install spacy
python -m spacy download en_core_web_sm
```

Set development configuration with your own private values (do not reuse credentials from a repository):

| Environment variable | Purpose |
| :--- | :--- |
| `MYSQL_HOST` | MySQL server host |
| `MYSQL_USER` | Development database user |
| `MYSQL_PASSWORD` | Private MySQL password |
| `MYSQL_DB` | Development database name |
| `FLASK_SECRET` | Random application session secret |

The application reads environment variables through python-dotenv and initializes its MySQL schema at startup. Review the [MySQL setup guide](MYSQL_SETUP_GUIDE.md) for database configuration and the [user manual](USER_MANUAL.md) for account setup. Do not publish real credentials or uploaded documents.

```powershell
python app.py
```

Open **[http://127.0.0.1:8082](http://127.0.0.1:8082)**. Use a dedicated local database and synthetic documents for testing. These instructions are based on the checked-in implementation; they have not been rerun as part of this README update.

## 🔌 Application Routes and Persistence

| Route | Purpose |
| :--- | :--- |
| `/login` | Authentication page |
| `/dashboard` | Main translation workspace |
| `/upload` | Single-file upload and translation |
| `POST /translate-batch` | Create batch translation job |
| `GET /batch-status/<job_id>` | Inspect batch progress |
| `GET /download-batch/<job_id>` | Download batch archive |
| `/glossary/add` | Add glossary rule |
| `/audit/logs` | Query audit records |
| `/analytics/export` | Export analytics |

These routes are application interfaces, not a versioned public API contract. Authentication and authorization must be evaluated per route before production use.

The principal MySQL tables are `users`, `translations`, `glossary`, `protected_terms`, `batch_jobs`, `analytics_summary`, `login_audit`, `audit_logs`, `translations_archive` and `app_settings`.

## 📊 Verification and Evidence

The repository includes test scripts and historical tooling reports. They are linked as engineering evidence, not as a new passing test claim.

| Verification area | Suggested reproduction |
| :--- | :--- |
| Text translation and masking | Submit synthetic contact details and inspect restoration |
| Glossary and DNT | Use overlapping protected and mapped terms in a sample document |
| Format handling | Translate small TXT, CSV, DOCX, XLSX and text-based PDF fixtures |
| Batch processing | Submit multiple synthetic documents and inspect job progress and ZIP |
| Access control | Verify staff and administrator permissions using test accounts |
| Persistence | Check translation history, audit records and analytics against the local test database |

[Pipeline tests](test_pipeline.py) · [Database tests](test_db.py) · [Implementation tests](test_implementation.py) · [Test runner](run_all_tests.py)

[Historical pytest report](pytest_report.txt) · [Ruff report](ruff_report.txt) · [Bandit report](bandit_report.txt) · [Semgrep report](semgrep_report.txt)

## 🔒 Security and Engineering Boundaries

- Masking covers recognized patterns and optional entities; it cannot guarantee that all private information is detected, especially across isolated text fragments and multiple languages.
- Translation sends processed text to an external provider. Do not use confidential or regulated data without a separate privacy and security assessment.
- The final output restores sensitive values. PDF overlays may leave original text recoverable and are not a secure redaction mechanism.
- Document layout, complex tables, formulas, scanned PDFs and provider failures need verification. The code includes copy/original-text fallback paths.
- Analytics demo values and heuristic confidence scores are not validated production performance metrics.
- Before production, review authorization on all endpoints, upload handling, secret management and stored files. Keep environment configuration and user data out of public version control.

## 📁 Repository Structure

```text
DocTranslator/
├── app.py                    # Flask application and MySQL integration
├── services/
│   ├── translatorr.py         # PII masking and translation pipeline
│   ├── filehandler.py         # Format-specific document processing
│   ├── glossary.py            # Terminology rules and placeholders
│   └── audit_service.py       # Audit events and export helpers
├── templates/                 # Server-rendered web interface
├── static/                    # Frontend resources
├── uploads/                   # Local file-processing workspace
├── requirement.txt            # Python dependencies
├── test_pipeline.py            # Pipeline verification
├── test_implementation.py      # Implementation checks
├── MYSQL_SETUP_GUIDE.md        # Database setup documentation
└── USER_MANUAL.md              # Application user guide
```

## 📚 Documentation

| Resource | Description |
| :--- | :--- |
| [User manual](USER_MANUAL.md) | Application workflows and usage |
| [MySQL setup guide](MYSQL_SETUP_GUIDE.md) | Database configuration |
| [MySQL migration](MYSQL_MIGRATION_COMPLETE.md) | Database migration history |
| [Implementation report](IMPLEMENTATION_REPORT.md) | Engineering implementation notes |
| [Implementation summary](IMPLEMENTATION_SUMMARY.md) | Feature and implementation overview |
| [Quick reference](QUICK_REFERENCE.md) | Project reference material |
| [Code review](Code%20Review.md) | Historical code review findings |

## 🧭 Future Direction

Potential extensions include additional languages, stronger multilingual PII recognition, placeholder-integrity validation, explicit translation failure reporting, OCR for scanned PDFs, formula-aware spreadsheet handling, durable batch queues and independent translation-quality evaluation. These are future improvements, not implemented claims.

---

<div align="center">

**DocTranslate Enterprise** · Privacy-Aware Document Translation

*Protect sensitive context. Translate consistently. Track workflows.*

[Live demo](https://doctranslator-production-3636f4b9.up.railway.app/) · [GitHub profile](https://github.com/Barath6860)

</div>
