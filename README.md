
# Statistical Research Assistant

An AI-powered statistical research assistant that helps students
translate research questions into appropriate statistical analyses.

## Project Overview

The application combines large language models, retrieval-augmented
generation (RAG), and deterministic statistical execution to guide
users through statistical research workflows.

Users will be able to:
- Describe a research question.
- Upload synthetic or appropriately de-identified datasets.
- Receive AI-generated statistical analysis recommendations.
- Review and approve an analysis plan.
- Execute statistical analyses using R.
- Interpret results with supporting explanations and references.

## Architecture

- **Frontend:** To be determined
- **Backend:** Python / FastAPI
- **LLM:** Ollama initially, with additional model providers planned
- **RAG:** Python embeddings and PostgreSQL with pgvector
- **Statistical Engine:** R
- **Cloud Infrastructure:** AWS
- **Infrastructure as Code:** Terraform

## Development Status

Initial project setup.

## Important Scope

This project is an educational research assistant.
It is not intended for clinical decision-making.
No protected health information (PHI) will be used.

