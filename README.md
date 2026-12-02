\# Maximo AI Cookbook



\### Practical AI Patterns for Enterprise Asset Management



!\[Status](https://img.shields.io/badge/status-active%20development-brightgreen)

!\[Chapters](https://img.shields.io/badge/chapters-10%20planned-blue)

!\[Python](https://img.shields.io/badge/python-3.12+-3776AB?logo=python)

!\[Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-black)

!\[Llama3](https://img.shields.io/badge/model-Llama%203-orange)

!\[Maximo](https://img.shields.io/badge/EAM-IBM%20Maximo-1261FE)

!\[AWS](https://img.shields.io/badge/AWS-roadmap-FF9900?logo=amazonaws)

!\[Portfolio](https://img.shields.io/badge/project-portfolio-gold)



A portfolio project exploring how Large Language Models (LLMs), Vector Search, Retrieval-Augmented Generation (RAG), and Cloud AI Services can improve maintenance management workflows in IBM Maximo and other Enterprise Asset Management platforms.



The Maximo AI Cookbook is a collection of practical, real-world artificial intelligence use cases designed specifically for Enterprise Asset Management (EAM) systems.



Unlike product demonstrations and marketing presentations, this repository focuses on reproducible implementations, measurable business value, and working prototypes that maintenance organizations can evaluate and adapt.



\---



\# Table of Contents



\- \[Project Vision](#project-vision)

\- \[Project Goals](#project-goals)

\- \[Guiding Principles](#guiding-principles)

\- \[Current Technology Stack](#current-technology-stack)

\- \[Cookbook Chapters](#cookbook-chapters)

&#x20; - \[Chapter 1: AI Work Log Enhancement](#chapter-1-ai-work-log-enhancement)

&#x20; - \[Planned Chapters](#planned-chapters)

\- \[Repository Structure](#repository-structure)

\- \[Future Roadmap](#future-roadmap)

\- \[Target Audience](#target-audience)

\- \[Why This Project Matters](#why-this-project-matters)

\- \[Disclaimer](#disclaimer)

\- \[Author](#author)



\---



\# Project Vision



For decades, Enterprise Asset Management platforms have focused on capturing maintenance information.



Modern AI presents an opportunity to help organizations understand, enrich, and utilize that information more effectively.



The objective of this project is not to replace maintenance professionals.



The objective is to reduce friction between work performed and knowledge captured.



By assisting technicians, planners, reliability engineers, and supervisors with documentation, classification, search, and analysis tasks, AI can help organizations preserve expertise while reducing administrative effort.



\---



\# Project Goals



This project seeks to answer the following questions:



\- Can AI improve maintenance documentation quality?

\- Can AI reduce technician data-entry burden?

\- Can historical maintenance knowledge become easier to discover?

\- Can AI assist with failure classification and coding?

\- Can vector search improve maintenance troubleshooting?

\- Can organizations implement AI solutions without expensive proprietary software?



Every chapter attempts to answer one of these questions through a practical implementation and evaluation.



\---



\# Guiding Principles



\## Solve Business Problems First



Technology exists to solve operational problems.



Every chapter begins with a maintenance or asset-management problem rather than a technology selection.



\---



\## Favor Practical Solutions



This repository prioritizes solutions that organizations can realistically implement using affordable and accessible technologies.



\---



\## Demonstrate Working Examples



Concepts are useful.



Working prototypes are better.



Each chapter includes:



\- Business problem

\- Solution architecture

\- Source code

\- Prompt engineering

\- Example data

\- Evaluation results

\- Lessons learned



\---



\## Measure Results



AI should not be deployed simply because it is interesting.



Each use case should demonstrate measurable value such as:



\- Reduced documentation effort

\- Improved data quality

\- Faster information retrieval

\- Improved maintenance planning

\- Increased knowledge retention



\---



\# Current Technology Stack



Current implementation:



\- IBM Maximo 7.6.1.3

\- Python

\- Ollama

\- Llama 3

\- Git

\- GitHub

\- Windows



Planned technologies:



\- AWS Bedrock

\- Amazon OpenSearch

\- Vector Databases

\- Retrieval-Augmented Generation (RAG)

\- Microsoft Azure AI Services

\- IBM watsonx

\- IBM Maximo Application Suite (MAS)



\---



\# Cookbook Chapters



\## Chapter 1: AI Work Log Enhancement



\*\*Status:\*\* Prototype Complete



\### Business Problem



Maintenance work logs are often brief, incomplete, and inconsistent.



Examples:



```text

Pump noisy.

Bearing replaced.

Started okay.

```



These records provide limited value for future troubleshooting, reliability analysis, and regulatory compliance.



\### AI Solution



Transform short technician notes into professional maintenance documentation while preserving the original meaning.



\### Example



Input:



```text

Pump noisy.

Bearing replaced.

Started okay.

```



Output:



```text

Excessive bearing noise was observed during inspection of the pump.



The affected bearing was removed and replaced.



Following completion of repair activities, the pump was restarted and tested under normal operating conditions.



Equipment operated normally and was returned to service.

```



\### Accomplishments



\- ✅ Git repository created

\- ✅ Prompt engineering framework established

\- ✅ Local LLM integration implemented

\- ✅ Ollama integration completed

\- ✅ Llama 3 model tested

\- ✅ End-to-end prototype operational

\- ✅ Chapter 1 documentation drafted



\---



\## Planned Chapters



\### Chapter 2: Failure Code Recommendation



Recommend problem, cause, and remedy codes based on technician notes and maintenance history.



\---



\### Chapter 3: Cause and Remedy Classification



Automatically classify maintenance activities into standardized reliability categories.



\---



\### Chapter 4: Repair Similarity Search



Use vector search and semantic retrieval to identify similar historical repairs.



\---



\### Chapter 5: Root Cause Knowledge Explorer



Allow maintenance personnel to search historical maintenance records using natural language.



\---



\### Chapter 6: Job Plan Assistant



Generate and improve maintenance job plans using AI-assisted recommendations.



\---



\### Chapter 7: PM Review Assistant



Analyze preventive maintenance activities and identify optimization opportunities.



\---



\### Chapter 8: Asset Classification Assistant



Improve consistency of asset classification across large equipment populations.



\---



\### Chapter 9: Inventory Description Standardization



Normalize inventory descriptions and reduce duplicate inventory records.



\---



\### Chapter 10: Shift Handoff Summary Generator



Generate concise operational summaries from completed work orders and maintenance activities.



\---



\# Repository Structure



```text

Maximo-AI-Cookbook

│

├── README.md

│

├── chapters

│   ├── chapter-01-worklog-enhancement

│   ├── chapter-02-failure-code-recommendation

│   ├── chapter-03-cause-remedy-classification

│   ├── chapter-04-repair-similarity-search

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



\---



\# Future Roadmap



\## Phase 1 - Local AI Prototypes



\- Build and validate use cases

\- Develop prompt libraries

\- Create evaluation methodology

\- Establish baseline metrics



\## Phase 2 - Vector Search and RAG



\- Build semantic maintenance search

\- Explore maintenance knowledge retrieval

\- Evaluate vector database platforms

\- Implement document retrieval workflows



\## Phase 3 - Cloud Architectures



\- AWS Bedrock integration

\- OpenSearch integration

\- Cost and scalability analysis

\- Architecture comparisons



\## Phase 4 - Production Reference Architectures



\- Industry-specific patterns

\- End-to-end implementation guidance

\- Deployment recommendations

\- Governance and security considerations



\---



\# Target Audience



This project is intended for:



\- Maintenance Managers

\- Reliability Engineers

\- Asset Managers

\- Maximo Consultants

\- Solution Architects

\- Data Analysts

\- AI Practitioners

\- Cloud Engineers

\- IT Managers



\---



\# Why This Project Matters



Organizations have spent decades attempting to improve maintenance data quality through:



\- User training

\- Process changes

\- Compliance initiatives

\- System customization



Yet maintenance documentation remains one of the most common challenges in Enterprise Asset Management.



Artificial intelligence offers a new approach.an independent research and development effort intended to explore practical AI applications within Enterprise Asset Management environments.



IBM Maximo, IBM watsonx, AWS, Microsoft Azure, and other referenced products remain the property of their respective owners.



\---



\# Author



\*\*John Charles Cosper\*\*



Enterprise Asset Management Consultant  

Maximo Specialist • Reporting Developer • AI Researcher



\---



> "The goal is not to make maintenance professionals better at data entry.

>

> The goal is to let maintenance professionals focus on maintenance while AI handles the paperwork."

