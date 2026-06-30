# PROJECT NAME: DOCTRANSLATE ENTERPRISE
## Document Type: User Manual
## Version: 1.0
## Prepared By: Documentation Team
## Date: 23 June 2026
## Company: Prodapt

---

# Table of Contents
1. [Introduction](#1-introduction)
2. [System Requirements](#2-system-requirements)
3. [User Roles and Permissions](#3-user-roles-and-permissions)
4. [Login and Logout](#4-login-and-logout)
5. [Dashboard Overview](#5-dashboard-overview)
6. [Interactive Translation](#6-interactive-translation)
7. [Bulk Translation](#7-bulk-translation)
8. [Text Translation](#8-text-translation)
9. [PII Masking](#9-pii-masking)
10. [Custom Glossary](#10-custom-glossary)
11. [Translation History](#11-translation-history)
12. [Audit Logs](#12-audit-logs)
13. [Analytics Dashboard](#13-analytics-dashboard)
14. [Notifications](#14-notifications)
15. [User Management](#15-user-management)
16. [Supported File Formats](#16-supported-file-formats)
17. [Translation Engines](#17-translation-engines)
18. [Error Messages and Troubleshooting](#18-error-messages-and-troubleshooting)
19. [Security Features](#19-security-features)
20. [Frequently Asked Questions (FAQ)](#20-frequently-asked-questions-faq)
21. [Best Practices](#21-best-practices)
22. [Contact and Support](#22-contact-and-support)
* [Appendices](#appendices)

---

# 1. Introduction

## 1.1 Purpose of the Application
The **DocTranslate Enterprise** portal is designed to provide secure, high-quality, and policy-compliant document translation services. In a modern global enterprise, translating sensitive communication, technical documents, and reports is a daily necessity. Standard online translation tools present significant risk by uploading data to external public servers, which compromises intellectual property and violates data privacy laws (like GDPR, HIPAA, and CCPA). 

DocTranslate Enterprise resolves this by running a secure, self-hosted web portal that scrubs Personally Identifiable Information (PII) locally, routes translations through secure enterprise APIs, applies customized terminology rules, and restores PII automatically—all within a unified, monitored workflow.

## 1.2 Portal Overview
DocTranslate Enterprise acts as a centralized middleware that links global employees with machine translation engines. Users upload their files, specify formatting, target languages, and glossary overrides. The portal handles file parsing, performs local regex-based and machine-learning-based data sanitization, translates the core contents, reconstructs the file layout, and returns the translated document to the user.

## 1.3 Main Objectives
* **Data Security & Privacy:** Block the leakage of personal information and proprietary code assets.
* **Terminology Consistency:** Keep brand, product, and technical terms standardized across languages.
* **Operational Efficiency:** Enable bulk upload and automated queuing for massive document packages.
* **Compliance & Auditing:** Track user activities, translation volumes, and system connections to maintain full visibility.

## 1.4 Key Features
* **Multi-format Support:** Handles Microsoft Word (.docx), Excel (.xlsx, .xls), PDF (.pdf), Text (.txt), and CSV (.csv).
* **Automatic PII Masking:** Detects and replaces names, phone numbers, email addresses, and employee IDs with tokens before external transit.
* **Custom Glossary Management:** Allows users and administrators to build custom dictionaries to enforce translation rules.
* **Role-Based Access Control (RBAC):** Restricts administrative settings and audit logs to authorized roles.
* **Robust Translation Queue:** Manages background batch processing with real-time progress indicators.

---

# 2. System Requirements

Before logging into DocTranslate Enterprise, ensure your workstation meets the following hardware and software requirements:

## 2.1 Supported Browsers
* **Google Chrome:** Version 110 or higher (Recommended)
* **Microsoft Edge:** Version 108 or higher
* **Mozilla Firefox:** Version 112 or higher
* **Safari:** Version 16 or higher (macOS)

> [!NOTE]
> Internet Explorer is not supported. Ensure JavaScript and Cookies are enabled in your browser settings.

## 2.2 Internet and Connectivity
* **Local Intranet/VPN:** Active connection to the corporate network is required if the system is hosted internally.
* **Bandwidth:** Minimum 5 Mbps upload/download speed for seamless document transfer. 15 Mbps is recommended for large batches.

## 2.3 Supported Operating Systems
* **Windows:** Windows 10 or 11
* **macOS:** macOS Ventura or Sonoma
* **Linux:** Ubuntu 22.04 LTS or higher

## 2.4 File Size & Count Limits
* **Maximum File Size:** 200 Megabytes (200MB) per single document.
* **Bulk Upload Limit:** Up to 10 files per batch, with a cumulative batch size limit of 500MB.

---

# 3. User Roles and Permissions

DocTranslate Enterprise enforces strict Role-Based Access Control (RBAC) to ensure that users only access features appropriate to their job function.

## 3.1 Role Descriptions

### 3.1.1 Employee
The standard user role. Employees utilize the translation features on a day-to-day basis. They can perform single and bulk document translation, use the custom masking inputs, configure local glossary terms, and view their personal translation history.

### 3.1.2 Manager
Managers have all Employee privileges plus team monitoring capability. They can access the Analytics Dashboard to view overall volume trends, monitor current background queues, and review translation quality scores.

### 3.1.3 Admin
The administrative role. Admins maintain full control of the application, manage the database, handle user onboarding and deletion, edit the system-wide custom glossary, inspect audit logs, and export system metrics.

## 3.2 Permissions Matrix

| Feature / Action | Employee | Manager | Admin |
| ---------------- | :------: | :-----: | :---: |
| Single Document Translation | Yes | Yes | Yes |
| Bulk Translation | Yes | Yes | Yes |
| Personal Translation History | Yes | Yes | Yes |
| View Team Usage Analytics | No | Yes | Yes |
| Manage System-Wide Glossary | No | No | Yes |
| User Onboarding & Management | No | No | Yes |
| View Audit Logs | No | No | Yes |
| Configure System Settings | No | No | Yes |

---

# 4. Login and Logout

This section walks you through accessing and exiting the portal securely.

## 4.1 Login Process
1. Open your web browser and navigate to the portal URL (e.g., `http://doctranslate.company.com` or local testing port `http://127.0.0.1:8082/login`).
2. The sign-in form is displayed.
3. Enter your corporate email address in the **Email address** field.
4. Enter your password in the **Password** field.
5. If triggered by security policy (e.g., after multiple failed attempts), complete the **Google reCAPTCHA** validation box.
6. Click the **Sign in** button.

```
+-----------------------------------------------------------------+
|                        PRODAPT LOGO                             |
|                                                                 |
|                 [ Sign In ]      [ Create Account ]             |
|                                                                 |
|   Email address:  [_______________________________________]     |
|   Password:       [_______________________________________]     |
|                                                                 |
|   [ ] Remember me                         Forgot password?      |
|                                                                 |
|                 [     Sign In button      ]                     |
+-----------------------------------------------------------------+
Figure 4.1: Sign In Interface Placeholder
```

## 4.2 Invalid Credentials
If you enter incorrect credentials, the screen will reload showing a red warning banner:
`Invalid username or password.`
If you leave a field blank, a toast alert will fly down from the top of the page stating:
`Inputs are blank — cannot process.`

## 4.3 Forgot Password and Token Reset
If you forget your password:
1. Click the **Forgot password?** link on the login card.
2. Enter your registered email address and click **Send Reset Link**.
3. Check your email inbox (or the portal's email sandbox simulation tab) for a message titled `Reset Your DocTranslate Password`.
4. Click the link provided in the email. You will be redirected to the Password Reset page.
5. Enter a new, strong password and confirm it.
6. Click **Update Password**.

## 4.4 Logout Process
To end your session and secure your data:
1. Click the **Sign Out** button located at the bottom of the sidebar menu.
2. The system clears your active session, cookies, and redirects you back to the main login screen.

> [!WARNING]
> Always sign out when leaving your workstation unattended. Sessions automatically timeout after 30 minutes of inactivity.

---

# 5. Dashboard Overview

Once logged in, you will land on the primary application Dashboard.

```
+-----------------------------------------------------------------+
| SIDEBAR |  HEADER: User Profile & Active Department            |
| - Trans |-------------------------------------------------------|
| - Bulk  |  MAIN APPLICATION AREA                                |
| - Text  |                                                       |
| - Hist  |  Contains target interface based on the active tab:   |
| - Audit |  Single upload forms, batch queues, text panels, or   |
| - Admin |  system charts.                                       |
|         |                                                       |
| [SignOut]                                                       |
+-----------------------------------------------------------------+
Figure 5.1: Main Layout Architecture Placeholder
```

## 5.1 Sidebar Menu Navigation
* **Translator Tab:** Single document interactive upload.
* **Bulk Translate Tab:** Multi-file batch uploader and queue.
* **Text Translate Tab:** Interactive raw text typing panel.
* **History Tab:** View list of past files and metadata records.
* **Audit Logs Tab:** (Admin Only) User logs, timestamps, and IP tracking.
* **System Settings Tab:** (Admin/Manager Only) Control API keys, document size limits, and reporting periods.

## 5.2 Header Section
The top header bar displays your logged-in username, active corporate department, and role status badge (Employee, Manager, or Admin).

---

# 6. Interactive Translation

The Interactive Translation module allows you to upload a single document, translate it machine-to-machine, and download the formatted result.

```
+-----------------------------------------------------------------+
|                       SINGLE DOCUMENT TRANSLATOR                |
|                                                                 |
| Source Language: [ English  ]     Target Language: [ Spanish  ] |
| Engine:          [ Google   ]     Department:      [ HumanRes ] |
| Custom Mask Words (comma-separated):                            |
| [ WebLogic, HR Portal, CEO                                   ] |
|                                                                 |
| Choose File: [  Browse...  ]  No file selected                  |
|                                                                 |
|                      [   Upload & Translate   ]                 |
+-----------------------------------------------------------------+
Figure 6.1: Single Document Upload Form Placeholder
```

## 6.1 Step-by-Step Single Translation
1. Click on the **Translator** tab in the sidebar.
2. Choose the **Source Language** (default is English) from the dropdown list.
3. Select the **Target Language** (e.g., Spanish, German, French, Chinese).
4. Choose the **Translation Engine** (e.g., Google Translator, DeepL Pro).
5. In the **Custom Mask Words** text field, input any proprietary terms, names, or codes you want masked during translation, separated by commas.
6. Click **Browse...** or **Choose File** and select your document from your local storage.
7. Click the **Upload & Translate** button.
8. The system will display a loading animation showing the masking, translation, and rebuilding phases.
9. Once completed, a green download button will appear. Click it to download your translated file.

---

# 7. Bulk Translation

Bulk Translation allows you to queue multiple files at once. The portal processes these files in the background, allowing you to monitor their progress.

```
+-----------------------------------------------------------------+
|                       BATCH TRANSLATION SYSTEM                  |
|                                                                 |
| Choose Files: [  Browse...  ]  3 files selected                 |
| Target Language: [ German  ]     Engine: [ Google ]             |
|                                                                 |
|                     [  Queue Batch Job  ]                       |
|-----------------------------------------------------------------|
| BATCH QUEUE STATUS:                                             |
| 1. annual_report.pdf    [======================= 100% ] Done    |
| 2. employee_list.xlsx   [============== 60%           ] Proc... |
| 3. system_log.txt       [                             ] Queued  |
|                                                                 |
| [ Download Batch ZIP ]                                          |
+-----------------------------------------------------------------+
Figure 7.1: Bulk Queue Interface Placeholder
```

## 7.1 Processing Bulk Jobs
1. Navigate to the **Bulk Translate** tab.
2. Select multiple files by holding the Ctrl (Windows) or Cmd (Mac) key while browsing files.
3. Choose the target language, translation engine, and department.
4. Click **Queue Batch Job**.
5. The page will reload and populate the batch table. Each file is assigned a tracking ID and progress indicator.
6. Click the **Refresh Queue** button to get the latest status (Queued, Processing, Completed, or Failed).
7. Once all files in the batch are finished, click the **Download Batch ZIP** button to download all translated documents compiled in a single compressed file.

---

# 8. Text Translation

If you do not want to translate a whole file, you can translate typed or pasted text block by block.

## 8.1 Text Translation Steps
1. Navigate to the **Text Translate** tab.
2. Select your languages using the dropdown menus above the text boxes.
3. Paste or type your text into the left-hand text box.
4. Click **Translate Text**.
5. The translated output appears in the right-hand text box.
6. Click **Copy to Clipboard** to copy the translated text instantly.

---

# 9. PII Masking

The Personally Identifiable Information (PII) Masking feature is a critical security layer. It operates locally on your server before files are submitted to external translators.

```
+-----------------------------------------------------------------+
|  ORIGINAL INPUT FILE                                            |
|  "Please contact Manager Alice Smith at alice.smith@prodapt.com" |
|                                 |                               |
|                                 v                               |
|  LOCAL SECURITY GATEWAY (Masking Engine)                        |
|  "Please contact Manager [NAME_1] at [EMAIL_1]"                 |
|                                 |                               |
|                                 v                               |
|  EXTERNAL TRANSLATOR ENGINE                                     |
|  "Por favor, contacte con el Administrador [NAME_1] en [EMAIL_1]"|
|                                 |                               |
|                                 v                               |
|  LOCAL RECONSTRUCTION (Restoration Engine)                      |
|  "Por favor, contacte con el Administrador Alice Smith          |
|   en alice.smith@prodapt.com"                                   |
+-----------------------------------------------------------------+
Figure 9.1: PII Masking Pipeline Architecture Placeholder
```

## 9.1 Masking Steps
1. **Extraction:** Text is parsed from the uploaded document format.
2. **Identification:** Regex models identify standard PII items:
   - **Names:** e.g., "John Doe" $\rightarrow$ `[NAME_1]`
   - **Email IDs:** e.g., "john.doe@company.com" $\rightarrow$ `[EMAIL_1]`
   - **Phone Numbers:** e.g., "123-456-7890" $\rightarrow$ `[PHONE_1]`
   - **Employee IDs:** e.g., "PRD12345" $\rightarrow$ `[EMP_1]`
3. **Translation:** The masked text is sent to the translator engine. The tokens (`[NAME_1]`, etc.) are ignored by the translator.
4. **Restoration:** The system replaces the tokens back with original, sensitive information before rebuilding the final download document.

---

# 10. Custom Glossary

The Glossary allows users to register strict rules for specific terms. This prevents the translator engine from making incorrect translations or translating product names.

## 10.1 Types of Glossary Term Entries
* **Direct Term Swap:** Translate a term to a specific word (e.g., `CEO` $\rightarrow$ `Director Ejecutivo`).
* **Do Not Translate:** Keep terms identical to source text (e.g., `WebLogic` $\rightarrow$ `WebLogic`).

## 10.2 Setting System-Wide Glossary Terms (Admin Only)
1. Go to **Settings** $\rightarrow$ **Glossary Manager**.
2. Click **Add New Entry**.
3. Input the Source Word, target translation, and notes.
4. Click **Save Rule**.

---

# 11. Translation History

The History dashboard helps users track their past works and redownload files if needed.

## 11.1 Viewing History
* Go to the **History** tab.
* The main list shows the File ID, original file name, user, department, target language, word count, confidence score, processing time, and timestamp.
* Click **Download** next to any record to fetch the translated file.
* Admins can filter the history table by Username, Department, and Date.

---

# 12. Audit Logs

(Admin Only)

The Audit Logs screen records every transaction and operational event in the system, maintaining full traceability for security compliance.

## 12.1 Log Entries
Each log entry contains:
* **Log ID:** Unique transaction number.
* **Timestamp:** Date and time of the event.
* **Username:** User who triggered the action.
* **Action Type:** e.g., `login`, `file_upload`, `export_csv`, `delete_user`.
* **Details:** Context of the action (e.g., "Uploaded test.docx for translation to German").
* **IP Address:** Device IP of the user.

---

# 13. Analytics Dashboard

Managers and Admins can view the Analytics Dashboard to monitor system usage, costs, and traffic.

## 13.1 Analytics KPI Metrics
* **Total Translations:** Total count of translated documents.
* **Total Words Processed:** Total sum of translated words.
* **Average File Size:** Average size of files uploaded.
* **Most Active Language Direction:** e.g., English $\rightarrow$ Spanish.
* **Weekly Activity Trends:** Chart showing daily translation counts.

---

# 14. Notifications

The application communicates success, errors, and system states through visual alerts and notifications.

## 14.1 Success Banners
A green toast alert appears at the top right of your screen when:
* A file successfully translates.
* Settings are updated.
* A user is saved.

## 14.2 Error Alerts
A red toast alert appears when a process fails:
`Translation failed. Please verify your file structure and try again.`

## 14.3 Email Notifications
When password reset requests are made or when background batch translations complete, the server sends system alerts containing direct tracking links.

---

# 15. User Management

(Admin Only)

Admins can manage user access from the User Management dashboard.

```
+-----------------------------------------------------------------+
|                       USER MANAGEMENT PANEL                     |
|                                                                 |
| Username:   [jane.doe       ]   Full Name: [Jane Doe          ] |
| Email:      [jane.doe@co.com]   Role:      [ Manager  ]       |
|                                                                 |
|                       [ Save User ]                             |
|-----------------------------------------------------------------|
| ACTIVE USERS:                                                   |
| 1. admin@prodapt.com     (Admin)     [Edit] [Delete]            |
| 2. manager@prodapt.com   (Manager)   [Edit] [Delete]            |
| 3. jane.doe@co.com       (Employee)  [Edit] [Delete]            |
+-----------------------------------------------------------------+
Figure 15.1: User Management Panel Placeholder
```

## 15.1 Adding an Employee/User
1. Open the **User Management** panel in Settings.
2. Enter the username, full name, and email address.
3. Select their corporate role (Employee, Manager, or Admin).
4. Click **Save User**. An activation email is simulated.

## 15.2 Disabling or Deleting a User
1. Click **Delete** next to the target user.
2. Confirm the action in the prompt. The user is instantly removed from database credentials and cannot log in.

---

# 16. Supported File Formats

DocTranslate Enterprise parses files, translates only the text blocks, and preserves formatting.

| File Type | Extension | Supported | Recommended Max Length |
| --------- | --------- | :-------: | ---------------------- |
| Word Document | .docx | **Yes** | 500 Pages |
| Excel Workbook | .xlsx, .xls | **Yes** | 100 Sheets |
| Portable Document | .pdf | **Yes** | 100 Pages |
| Plain Text File | .txt | **Yes** | 10,000 Lines |
| Comma-Separated Values | .csv | **Yes** | 50,000 Rows |

---

# 17. Translation Engines

DocTranslate integrates with several enterprise translation APIs:

* **Google Cloud Translation API:** Offers fast and accurate translation for general documents.
* **DeepL Pro API:** Best choice for European languages and technical writing.
* **Amazon Translate:** Fast and efficient engine for simple data sets and spreadsheets.

---

# 18. Error Messages and Troubleshooting

The table below lists common errors, their causes, and resolutions.

| Code / Message | Primary Cause | Recommended Solution |
| -------------- | ------------- | -------------------- |
| `Inputs are blank — cannot process.` | Username or password fields left empty. | Enter full credentials and try again. |
| `Empty file uploaded` | The uploaded file contains 0 bytes. | Verify the file is not corrupted and contains content. |
| `Unsupported file format` | File format is not supported (e.g., .zip, .png). | Ensure the file extension is .pdf, .docx, .xlsx, .txt, or .csv. |
| `Translation failed` | API key issue or server-side parsing crash. | Check the settings page API connectivity and retry. |
| `No translatable content found` | File only contains images or non-text layouts. | Run OCR on scanned documents before uploading. |
| `Batch translation errors` | Timeout while processing multiple large documents. | Split large files or decrease batch size. |

---

# 19. Security Features

* **Local PII Scrubbing:** All names, emails, and phone numbers are replaced with tokens locally. Only sanitized tokens leave your server.
* **Password Encryption:** Passwords are encrypted using bcrypt before being saved.
* **Audit Trails:** Logs user actions, including file actions and IP addresses.
* **Session Lifetime:** Automatically logs users out after 30 minutes of inactivity.

---

# 20. Frequently Asked Questions (FAQ)

### Q1: What is the maximum file size I can upload?
The maximum file size limit for a single document upload is 200MB.

### Q2: What languages are supported by the portal?
The portal supports over 100 languages, including Spanish, German, French, Chinese, Japanese, and Hindi.

### Q3: How does PII masking work?
The portal scans documents locally, replaces PII with tokens (e.g., `[NAME_1]`), translates the text, and restores the original PII locally before saving the final document.

### Q4: Are my documents stored permanently on the server?
No, uploaded documents and translated output files are automatically deleted after 24 hours.

### Q5: Can I translate scanned PDF documents?
Scanned PDFs containing only images must be converted using OCR (Optical Character Recognition) software before uploading.

### Q6: Can I use custom glossaries for bulk translations?
Yes, system-wide glossaries apply to bulk translations automatically.

### Q7: How do I change my login password?
Navigate to the Profile section and click the "Change Password" option.

### Q8: What happens if a translation times out?
The portal will mark the job status as "Failed". Try splitting the document or choose a different engine.

### Q9: Who can access the audit logs?
Audit logs are restricted to the Admin role only.

### Q10: How can I verify that my Excel spreadsheet formatting is preserved?
The engine parses text within individual cells, translates it, and writes the output back to those exact cells, preserving formulas and cell layouts.

### Q11: Can I cancel a queued bulk job?
Queue cancellation is restricted to Managers and Admins.

### Q12: Why does the system-wide glossary fail to apply to my single word translations?
Verify the glossary word spelling matches exactly (glossary rules are case-sensitive).

### Q13: Does DocTranslate support DOC files?
No, only modern XML-based DOCX files are supported. Save old .doc files as .docx in MS Word before uploading.

### Q14: Is my network connection to the server encrypted?
Yes, the application enforces HTTPS encryption for all web traffic.

### Q15: How long do password reset tokens last?
Reset tokens sent via email expire after 1 hour.

### Q16: How do I request a new user role?
Contact your IT department or a system administrator to update your user role.

### Q17: Can I export translation history?
Yes, Admins and Managers can export history to a CSV file.

### Q18: What translation engine should I select for technical documentation?
DeepL Pro is recommended for technical documents in European languages.

### Q19: Why does the portal show an invalid database connection warning?
This occurs when the MySQL server is offline. Contact your system administrator.

### Q20: Can I upload a password-protected PDF file?
No, password-protected or encrypted files must be unlocked before upload.

---

# 21. Best Practices

* **Clean Documents:** Remove unnecessary blank pages and empty sheets before uploading to speed up translation.
* **Pre-validate Glossary Terms:** Test custom glossary terms with a quick text translation before translating large documents.
* **Manage Batch Processing:** Avoid queueing multiple massive folders simultaneously. Let one batch finish before queueing the next.
* **Review Output:** Check low-confidence translations to ensure technical terms are translated correctly.

---

# 22. Contact and Support

* **Support Desk Email:** `doctranslate.support@prodapt.com`
* **System Administrator Contact:** `it.admin@prodapt.com`
* **Escalation Path:** If a critical portal failure occurs, contact the IT Service Desk and open a High Priority (P1) incident ticket.

---

# Appendices

### Appendix A – Glossary of Terms
* **Masking:** Replacing sensitive data with placeholder tokens.
* **Restoration:** Replacing placeholder tokens with original text data.
* **Metadata:** Information about your files (like size, pages, and format) rather than the contents themselves.

### Appendix B – Acronyms
* **PII:** Personally Identifiable Information
* **RBAC:** Role-Based Access Control
* **GDPR:** General Data Protection Regulation
* **SRI:** Subresource Integrity
* **API:** Application Programming Interface

### Appendix C – Keyboard Shortcuts
* **Ctrl + Enter:** Execute translation in Text Translate tab.
* **Tab:** Navigate input fields.
* **Esc:** Dismiss notifications and preview modals.

### Appendix D – Supported Languages
* **European:** Spanish, French, German, Italian, Portuguese, Russian, Dutch.
* **Asian:** Chinese (Simplified/Traditional), Japanese, Korean, Hindi, Vietnamese, Tamil.
* **Middle Eastern:** Arabic, Hebrew, Persian, Turkish.

### Appendix E – Version History
* **v1.0 (23 June 2026):** Initial Release. Fully parameterized SQL migration structures and local PII masking pipelines.
