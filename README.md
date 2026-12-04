# Maximo AI Cookbook

### Practical AI Patterns for Enterprise Asset Management

![Status](https://img.shields.io/badge/status-active%20development-brightgreen)
![Chapters](https://img.shields.io/badge/chapters-10%20planned-blue)
![Python](https://img.shields.io/badge/python-3.12+-3776AB?logo=python)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-black)
![Llama3](https://img.shields.io/badge/model-Llama%203-orange)
![Maximo](https://img.shields.io/badge/EAM-IBM%20Maximo-1261FE)
![AWS](https://img.shields.io/badge/AWS-roadmap-FF9900?logo=amazonaws)
![Portfolio](https://img.shields.io/badge/project-portfolio-gold)

A portfolio project exploring practical applications of Artificial Intelligence within Enterprise Asset Management (EAM) environments, with a primary focus on IBM Maximo.

The Maximo AI Cookbook is a collection of working AI prototypes, evaluation frameworks, implementation patterns, and lessons learned from applying AI to real maintenance and asset-management problems.

Unlike product demonstrations and marketing presentations, this repository focuses on practical business value, reproducible implementations, measurable outcomes, and real-world maintenance workflows.

---

# Table of Contents

- [Project Vision](#project-vision)
- [Project Goals](#project-goals)
- [Guiding Principles](#guiding-principles)
- [Current Technology Stack](#current-technology-stack)
- [Cookbook Chapters](#cookbook-chapters)
  - [Chapter 1: AI Work Log Enhancement](#chapter-1-ai-work-log-enhancement)
  - [Planned Chapters](#planned-chapters)
- [Repository Structure](#repository-structure)
- [Future Roadmap](#future-roadmap)
- [Target Audience](#target-audience)
- [Why This Project Matters](#why-this-project-matters)
- [Disclaimer](#disclaimer)
- [Author](#author)

---

# Project Vision

For decades, Enterprise Asset Management systems have focused on collecting maintenance data.

Modern AI presents an opportunity to help organizations capture, organize, classify, and utilize maintenance information more effectively.

The objective of this project is not to replace maintenance professionals.

The primary objective is to reduce administrative effort and allow maintenance professionals to focus on maintaining equipment rather than performing repetitive documentation and data-entry activities.

By assisting technicians, planners, reliability engineers, supervisors, and administrators, AI can help organizations preserve operational knowledge while reducing friction between work performed and information captured.

---

# Project Goals

This project seeks to answer the following questions:

- Can AI reduce maintenance administration effort?
- Can AI improve maintenance documentation quality?
- Can AI assist with classification and coding activities?
- Can AI simplify asset onboarding processes?
- Can AI improve PM coverage and maintenance planning?
- Can historical maintenance knowledge become easier to discover?
- Can organizations implement AI solutions using affordable technologies?
- Can practical AI solutions be built using Maximo and open-source tools?

Every chapter explores one business problem through a working implementation and documented evaluation.

---

# Guiding Principles

## Solve Business Problems First

Technology exists to solve operational problems.

Every chapter begins with a maintenance or asset-management challenge rather than a technology selection.

---

## Favor Practical Solutions

This repository prioritizes approaches that organizations can realistically implement using affordable and accessible technologies.

---

## Demonstrate Working Examples

Concepts are useful.

Working prototypes are better.

Each chapter includes:

- Business problem
- Solution architecture
- Source code
- Prompt engineering
- Example data
- Evaluation results
- Lessons learned

---

## Measure Results

AI should not be deployed simply because it is interesting.

Each use case should demonstrate measurable value such as:

- Reduced documentation effort
- Reduced data-entry effort
- Improved data quality
- Improved maintenance planning
- Improved consistency
- Better knowledge retention

---

# Current Technology Stack

Current implementation:

- IBM Maximo 7.6.1.3
- Python
- Ollama
- Llama 3
- Git
- GitHub
- Windows

Planned technologies:

- AWS Bedrock
- Amazon OpenSearch
- Vector Databases
- Retrieval-Augmented Generation (RAG)
- Microsoft Azure AI Services
- IBM watsonx
- IBM Maximo Application Suite (MAS)

---

# Cookbook Chapters

## Chapter 1: AI Work Log Enhancement

**Status:** ✅ Complete

### Business Problem

Maintenance work logs are frequently brief, inconsistent, and difficult to use for future troubleshooting and analysis.

### Objective

Determine whether AI can improve maintenance documentation quality while reducing the effort required to create useful work logs.

### Approach

A local AI workflow was developed using:

- Ollama
- Llama 3
- Python
- Prompt engineering
- Few-shot examples
- Automated test execution

### Results

Testing demonstrated that AI can significantly improve:

- Readability
- Consistency
- Professional tone
- Documentation quality

Testing also revealed that models may introduce unsupported assumptions when examples and instructions conflict.

### Key Finding

The most important lesson learned was:

> When prompt instructions and examples conflict, model behavior may be influenced more strongly by examples than by the rules.

Refining example data produced substantially greater improvement than simply adding additional prompt restrictions.

### Final Assessment

✅ Technical Success

✅ Business Value Demonstrated

✅ Prompt Engineering Lessons Captured

✅ Chapter Complete

---

## Planned Chapters

### Chapter 2: Failure Code Recommendation

**Status:** Next Planned Chapter

Use AI-assisted classification to recommend Problem, Cause, and Remedy codes from existing Maximo Failure Hierarchies.

---

### Chapter 3: AI Asset Onboarding Assistant

Extract asset information from equipment documentation and generate proposed Maximo asset records.

---

### Chapter 4: Job Plan Recommendation Assistant

Match new assets to existing job plans or recommend creation of new job plans.

---

### Chapter 5: PM Creation Assistant

Generate preventive maintenance recommendations and PM candidates based on asset characteristics.

---

### Chapter 6: Assets Without PM Coverage

Identify assets lacking preventive maintenance coverage and recommend corrective actions.

---

### Chapter 7: Repair Similarity Search

Use semantic search and vector technologies to identify historical repairs similar to current maintenance activities.

---

### Chapter 8: Root Cause Knowledge Explorer

Allow maintenance personnel to search maintenance history using natural language.

---

### Chapter 9: Inventory Description Standardization

Normalize inventory descriptions and reduce duplicate inventory records.

---

### Chapter 10: Shift Handoff Summary Generator

Generate operational summaries from completed work orders and maintenance activities.

---

# Repository Structure

```text
Maximo-AI-Cookbook
│
├── README.md
│
├── chapters
│   ├── chapter-01-worklog-enhancement
│   ├── chapter-02-failure-code-recommendation
│   ├── chapter-03-asset-onboarding-assistant
│   ├── chapter-04-job-plan-recommendation
│   └── ...
│
├── architectures
│
├── docs
│
├── presentations
│
├── sample-data
│
├── screenshots
│
├── prompts
│
└── scripts
```

---

# Future Roadmap

## Phase 1 - Local AI Prototypes

- Build and validate use cases
- Develop prompt libraries
- Create evaluation methodologies
- Establish baseline metrics

## Phase 2 - Classification and Automation

- Failure code recommendation
- Asset onboarding workflows
- PM generation workflows
- Job plan recommendation

## Phase 3 - Semantic Search and RAG

- Build maintenance knowledge search
- Explore retrieval workflows
- Evaluate vector database platforms
- Implement document retrieval architectures

## Phase 4 - Cloud Architectures

- AWS Bedrock integration
- OpenSearch integration
- Cost and scalability analysis
- Architecture comparisons

## Phase 5 - Production Reference Architectures

- Industry-specific patterns
- Governance approaches
- Deployment recommendations
- Security considerations

---

# Target Audience

This project is intended for:

- Maintenance Managers
- Reliability Engineers
- Asset Managers
- Maximo Consultants
- Solution Architects
- Data Analysts
- AI Practitioners
- Cloud Engineers
- IT Managers

---

# Why This Project Matters

Organizations have spent decades attempting to improve maintenance data quality through:

- User training
- Process changes
- Compliance initiatives
- System customization

Yet many organizations continue to struggle with maintenance administration workloads, data quality issues, incomplete work histories, inconsistent coding, and missing preventive maintenance coverage.

Artificial intelligence offers a new approach.

Rather than asking maintenance personnel to become better administrators, organizations can use AI to reduce repetitive clerical effort while preserving operational knowledge.

The result can be:

- Better maintenance history
- Improved data quality
- ximo, IBM watsonx, AWS, Microsoft Azure, and other referenced products remain the property of their respective owners.

---

# Author

**John Charles Cosper**

Enterprise Asset Management Consultant  
Maximo Specialist • Reporting Developer • AI Researcher

---

> "The goal is not to make maintenance professionals better at data entry.
>
> The goal is to let maintenance professionals focus on maintenance while AI handles the paperwork."