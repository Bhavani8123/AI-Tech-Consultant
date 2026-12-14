# AI Tech Consultant – Business Labs Assignment

## Project Overview

This project is a Python-based AI Tech Consultant prototype developed for the Business Labs assignment.

It contains three main components:

1. **Knowledge Brain:** Collects support articles, extracts content, searches for relevant information, answers questions with citations, and escalates unanswered questions.
2. **Inbox Agent:** Classifies customer emails, generates suggested replies using the Knowledge Brain API, and allows human review and approval.
3. **Meeting to Scope Agent:** Extracts requirements from meeting transcripts, checks related knowledge, estimates development hours, generates a project scope, and compares follow-up changes.

## Technologies Used
 
- Python 3.10
- FastAPI
- Uvicorn
- Requests
- BeautifulSoup
- JSON
- HTML/XML parsing

## Project Structure

- `crawler.py` – Retrieves sitemap URLs.
- `article_extractor.py` – Extracts content from a support article.
- `multi_article_extractor.py` – Extracts a sample of support articles.
- `validate_articles.py` – Checks extracted article content.
- `chunker.py` – Splits article content into smaller chunks.
- `search_brain.py` – Searches the knowledge base using keywords.
- `knowledge_brain.py` – Generates answers with citations or escalates questions.
- `api.py` – Provides Knowledge Brain API endpoints.
- `inbox_agent.py` – Classifies emails and prepares suggested replies.
- `meeting_to_scope.py` – Generates project scope and compares follow-up requirements.
- `meeting_transcript.txt` – Original customer meeting transcript.
- `meeting_followup.txt` – Follow-up meeting transcript.
- `articles.json` – Extracted article data.
- `project_scope.json` – Original project scope.
- `change_report.json` – Follow-up change report.
- `approved_scope.json` – Approved revised project scope.

## Installation

1. Open the project folder in VS Code.
2. Create and activate a Python virtual environment.
3. Install the required packages:

```bash
pip install requests beautifulsoup4 fastapi uvicorn
```

## How to Run

### 1. Start the Knowledge Brain API

Open a terminal and run:

```bash
uvicorn api:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

### 2. Run the Knowledge Brain

Run the ingestion process through the API or execute the extraction and chunking scripts.

### 3. Run the Inbox Agent

Keep the API server running. Open another terminal and execute:

```bash
python inbox_agent.py
```

Review the suggested response and approve, edit, or reject it.

### 4. Run the Meeting to Scope Agent

Keep the API server running. Execute:

```bash
python meeting_to_scope.py
```

The program generates the original scope, compares follow-up requirements, calculates revised estimated hours, and asks for human approval.

## API Endpoints

| Method | Endpoint | Purpose |

| GET | `/health` | Checks API health |
| POST | `/query` | Queries the Knowledge Brain |
| POST | `/escalations` | Creates an escalation |
| GET | `/escalations` | Lists escalations |
| POST | `/escalations/{escalation_id}/resolve` | Resolves an escalation |
| GET | `/ingestion/status` | Checks ingestion status |
| POST | `/ingestion/run` | Runs the ingestion process |

## Human Review

Human review is included in the Inbox Agent and Meeting to Scope Agent. Unanswered customer questions are escalated instead of receiving unsupported responses. Suggested email replies require approval before use, and revised project scopes require approval before being saved as approved.

## Current Implementation and Limitations

This submission is a working prototype demonstrating the three main workflows.

- The Knowledge Brain currently processes a limited sample of five support articles.
- Search currently uses keyword-based retrieval rather than vector embeddings.
- Email classification uses rule-based logic; no live email integration is implemented.
- Meeting feasibility checks and effort estimates use simplified rules and require technical validation.
- Human review is required for uncertain answers and scope changes.

## Conclusion

This project demonstrates how a Knowledge Brain API can support customer email responses and meeting-based project scoping through a connected, human-reviewed workflow.