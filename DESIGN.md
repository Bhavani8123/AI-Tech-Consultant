# System Design – AI Tech Consultant

## 1. Architecture Overview

The application consists of three connected components:

- Knowledge Brain
- Inbox Agent
- Meeting to Scope Agent

The Knowledge Brain acts as the central information source. The other two agents communicate with it through a FastAPI service.

## 2. Knowledge Brain

### Workflow

1. Retrieve support website sitemap.
2. Identify support article URLs.
3. Extract article content using Requests and BeautifulSoup.
4. Validate extracted content.
5. Divide content into smaller chunks.
6. Search relevant chunks using keyword matching.
7. Generate an answer with an article citation.
8. Escalate questions when reliable information is unavailable.

### Main Components

- `crawler.py`
- `multi_article_extractor.py`
- `article_extractor.py`
- `chunker.py`
- `search_brain.py`
- `knowledge_brain.py`
- `api.py`

## 3. Knowledge Brain API

FastAPI exposes endpoints for:

- Asking questions.
- Creating and viewing escalations.
- Resolving escalations.
- Checking ingestion status.
- Running article ingestion.

The API allows other agents to reuse the Knowledge Brain functionality.

## 4. Inbox Agent

### Workflow

1. Receive customer email text.
2. Classify the email using predefined keyword rules.
3. Send the email question to the Knowledge Brain API.
4. Retrieve relevant information and citations.
5. Generate a suggested response when information is available.
6. Escalate unsupported questions.
7. Ask a human reviewer to approve, edit, or reject the response.
8. Save review feedback.

### Main Component

`inbox_agent.py`

## 5. Meeting to Scope Agent

### Workflow

1. Read the original meeting transcript.
2. Extract customer requirements.
3. Send each requirement to the Knowledge Brain API.
4. Check whether related information is available.
5. Estimate development hours using predefined rules.
6. Generate the original project scope.
7. Read the follow-up transcript.
8. Identify added, removed, and unchanged requirements.
9. Calculate revised estimated hours.
10. Request human approval.
11. Save the approved revised scope.

### Main Component

`meeting_to_scope.py`

## 6. Data Storage

The prototype uses JSON and text files for local storage.

- `articles.json` – Extracted articles.
- `chunks.json` – Article chunks.
- `inbox_feedback.json` – Inbox review feedback.
- `project_scope.json` – Original project scope.
- `change_report.json` – Follow-up changes and estimates.
- `approved_scope.json` – Approved revised scope.

## 7. Human-in-the-Loop Design

Human review is important for reliability.

- Unsupported customer questions are escalated.
- Email drafts require human approval.
- Revised project scopes require human approval.
- Technical feasibility and estimates require further validation.

## 8. Current Design Limitations

This is a prototype implementation. It currently uses keyword-based search, rule-based email classification, and simplified estimation logic. Production deployment would require a larger knowledge base, semantic retrieval, stronger validation, persistent database storage, and email integration.