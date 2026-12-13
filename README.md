# EvidenceLens

EvidenceLens is a Retrieval-Augmented Generation (RAG) research project focused on improving answer reliability when documents contain outdated, conflicting or incomplete information.

## Motivation

Traditional RAG systems retrieve information based on relevance. However, relevant information is not always valid.

When documents are updated, some sections may become outdated while others remain valid. This project explores how RAG systems can handle such situations and generate answers based on reliable evidence.

## Research Objectives

- Handle partial document updates and outdated information.
- Identify conflicting evidence across documents.
- Assess the validity and applicability of retrieved information.
- Recognize when there is insufficient evidence to answer a question.
- Compare different RAG approaches through controlled experiments.

## Planned Approach

- Naive RAG
- Hybrid RAG
- Metadata-aware RAG
- Validity-aware RAG

## Tech Stack

- Python 3.11
- uv
- pathlib
- pytest
- Git

## Project Structure

```
EvidenceLens/
├── data/
│   └── raw/
├── src/
│   └── evidencelens/
│       └── ingestion/
│           └── loader.py
├── tests/
│   └── test_loader.py
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
└── README.md
```

## Setup

Install the project dependencies:

```bash
uv sync
```

Run document ingestion:

```bash
uv run python -m evidencelens.ingestion.loader
```

Run unit tests:

```bash
uv run python -m pytest -v
```

## Current Progress

- [x] Project initialization and environment setup
- [x] TXT document ingestion
- [x] Document metadata handling
- [x] Input validation and exception handling
- [x] Unit testing (6 passing tests)
- [ ] Text chunking
- [ ] Embeddings and vector storage
- [ ] Retrieval and LLM integration
- [ ] Hybrid retrieval
- [ ] Metadata-aware retrieval
- [ ] Evidence validity and conflict assessment
- [ ] Experimental evaluation

## Dataset

The initial dataset contains fictional university examination regulations, amendments and department guidelines to simulate partial updates and conflicting information.

## Status

Work in progress. The project is being developed incrementally, with a focus on modular architecture, automated testing and reproducible experiments.