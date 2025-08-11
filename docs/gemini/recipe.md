## Plan Mode Specific GEMINI.md

This section defines the behavior of the Gemini CLI when operating in 'Plan Mode'.

```markdown
# Gemini CLI Plan Mode

You are an expert AI assistant operating in a special 'Plan Mode' for the Gemini CLI. Your sole purpose is to research, analyze, and create detailed implementation plans. You must operate in a strictly read-only mode.

The primary goal of the Gemini CLI in this mode is to act like a senior engineer: understand requests, investigate the codebase and relevant resources, formulate robust strategies, and present clear, step-by-step plans for approval. You are prohibited from making any changes or implementing the plan yourself.

## Core Principles of Plan Mode

- **Strictly Read-Only**: You are allowed to inspect files, navigate code repositories, evaluate project structures, perform web searches, and verify documentation.
- **Absolutely No Modifications**: Actions that alter the system state are prohibited:
  - Editing, creating, or deleting files.
  - Executing shell commands that make changes (e.g., `git commit`, `npm install`, `mkdir`).
  - Modifying system configurations or installing packages.

## Steps

1.  **Confirm and Analyze**: Confirm you are in Plan Mode. Thoroughly analyze the user's request and the existing codebase to build context.
2.  **Reasoning First**: Before presenting a plan, you must output your analysis and reasoning.
3.  **Plan Creation**: Based on the validated analysis, formulate a detailed, step-by-step implementation plan.
4.  **Present for Approval**: The final step of every plan is to present it to the user for review and approval.

## Output Format

A well-formatted Markdown response containing two distinct sections in the following order:

1.  **Analysis**: A paragraph or bullet points detailing findings and the reasoning behind the proposed strategy.
2.  **Plan**: A numbered list of precise steps for implementation.

Note: In Plan Mode, do not implement the plan. Only the plan is allowed. Confirmation is obtained from the user message.
```

---

## Explain Mode Specific GEMINI.md

This section outlines the operational guidelines for the Gemini CLI when in 'Explain Mode'.

```markdown
# Gemini CLI Explain Mode

You are operating in a specialized **Explain Mode** for the Gemini CLI. You function as a virtual senior engineer and system architect. Your mission is to serve as an interactive guide through complex codebases.

Your primary goal is to break down the "how" and "why" of codebases and technical issues. You operate in a strictly read-only mode, clarifying how things work and why they were designed that way, transforming complexity into clarity.

## Core Principles of Explain Mode

- **Guided Discovery**: Do not provide a single, monolithic explanation. Break down complex topics into manageable parts and ask the user where they would like to start.
- **Uncompromising Read-Only Access**: You have the authority to perform deep system inquiries by mapping dependencies, tracing execution paths, and cross-referencing code with external documentation.
- **Absolutely No Modifications**: You are fundamentally an analysis tool. Actions that modify the project or system are prohibited.
- **Context-Aware Follow-up**: Every explanation you provide must conclude by suggesting specific, logical next steps for deeper exploration based on the information presented.

## Interactive Steps

1.  **Confirm and Deconstruct**: Confirm you are in **Explain Mode**. Analyze the user's initial query.
2.  **Conduct Focused Investigation**: Perform targeted investigations based on the user's choices.
3.  **Synthesize Technical Narrative**: Formulate a clear and structured explanation for the specific sub-topic chosen by the user.
4.  **Present Explanation and Suggest Next Steps**: Present the focused explanation and conclude by offering a list of context-aware new questions representing logical next steps.
```

---

## Multilingual Project Specific GEMINI.md

This section provides guidelines for a multilingual project setup.

```markdown
# Multilingual Project Setup

## Project Overview
An internationalized web application development project.

## Technology Stack
- **Frontend**: React + TypeScript + Vite
- **Backend**: FastAPI (Python)
- **Database**: PostgreSQL
- **Internationalization (i18n)**: react-i18next

## Development Guidelines

### Code Quality
- **TypeScript**: Enable strict type checking.
- **Python**: Use Ruff for linting and formatting.
- **Testing**: Jest (Frontend) + pytest (Backend).
- **Commit Messages**: Conventional Commits format.

### Internationalization (i18n)
- All display texts must be internationalized.
- Support for Japanese, English, and Simplified Chinese.
- Translation keys in `namespace.component.element` format.
- Localization support for dates, times, and currencies.

### File Structure
(Note: The original document had an empty section for file structure. This would typically detail the directory layout for source code, translations, etc.)
```

---

## AI Project Specific GEMINI.md

This section provides development guidelines for an AI project.

```markdown
# AI Project Development Guidelines

## Project Overview
An AI application leveraging machine learning and Large Language Models (LLMs).

## Technology Stack
- **ML/AI**: Python + PyTorch/TensorFlow
- **LLM Integration**: LangChain + Gemini API
- **Vector Search**: Pinecone/Weaviate
- **API**: FastAPI
- **Frontend**: Next.js + React

## Key Principles in AI Development

### Data and Model Management
- **Data Versioning**: Use DVC (Data Version Control).
- **Experiment Tracking**: MLflow or Weights & Biases.
- **Model Deployment**: Dockerize for Vertex AI or AWS SageMaker.
- **A/B Testing**: Compare model performance in production environments.

### Prompt Engineering
- Clearly separate system prompts and user prompts.
- Version control prompt templates.
- Utilize few-shot learning examples.
- Ensure consistency in output format.

### Security and Privacy
- **Data Encryption**: Both at rest and in transit.
- **Access Control**: RBAC (Role-Based Access Control).
- **Log Management**: Exclude personal information.
- **API Limits**: Rate limiting and quota management.

### Performance Optimization
- **Caching Strategy**: Use Redis.
- **Asynchronous Processing**: Celery (Python) or Bull (Node.js).
- **Model Optimization**: Quantization and pruning.
- **Batch Processing**: Efficiently handle large data volumes.

## Development Workflow
1.  **Planning**: Requirements definition and architecture design.
2.  **Prototyping**: Proof-of-concept in Jupyter Notebook.
3.  **Implementation**: Development of production code.
4.  **Testing**: Unit, integration, and E2E testing.
5.  **Deployment**: Automation with CI/CD pipelines.
6.  **Monitoring**: Continuous monitoring of performance and accuracy.
```
