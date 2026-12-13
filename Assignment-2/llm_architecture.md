# Assignment 2 - LLM and Chatbot Architecture

## 1. Self-Assessment

My current self-assessment is:

| Technology | Rating | Explanation |
|---|---|---|
| Large Language Models (LLM) | B | I understand LLM concepts, API integration, prompting, and basic application development. I am continuing to improve my ability to build advanced LLM systems independently. |
| Deep Learning | B | I have practical experience with deep learning concepts and computer vision models, including YOLOv5 and PyTorch. |
| Artificial Intelligence (AI) | A | I have independently worked on AI-based projects involving reasoning, automation, and computer vision. |
| Machine Learning (ML) | B | I understand supervised and unsupervised learning, model training, evaluation, and practical ML workflows. |

These ratings reflect my current practical knowledge and willingness to continuously learn new technologies.

## 2. Key Architectural Components of an LLM-Based Chatbot

### Introduction

An LLM-based chatbot is an application that uses a Large Language Model to understand user queries and generate human-like responses.

Unlike traditional rule-based chatbots, LLM-based systems can understand natural language, maintain conversational context, summarize information, and answer questions across different topics.

### High-Level Architecture

The architecture generally consists of the following components:

1. User Interface
2. Backend Application
3. Input Processing
4. Prompt Management
5. Large Language Model
6. Knowledge Retrieval System
7. Response Processing
8. Conversation Memory
9. Monitoring and Security

### 1. User Interface

The user interface allows users to interact with the chatbot through text or other supported input methods.

It can be developed using React, HTML, CSS, or a mobile application framework.

### 2. Backend Application

The backend acts as the central communication layer between the frontend and AI components.

A framework such as FastAPI or Flask can receive user requests, validate inputs, communicate with the LLM, and return generated responses.

### 3. Input Processing

The application processes incoming user messages before sending them to the model.

This stage may include input validation, text normalization, token limits, and security checks.

### 4. Prompt Management

Prompt engineering provides instructions and context to guide the model's behavior.

A system prompt can define the chatbot's role, response format, limitations, and expected behavior.

### 5. Large Language Model

The LLM is the main intelligence component.

Models such as GPT, Llama, and Gemma can interpret user input and generate responses based on their learned patterns and provided context.

The model can be accessed through an API or deployed locally, depending on the application requirements.

### 6. Knowledge Retrieval System

For applications that require organization-specific or frequently updated information, a Retrieval-Augmented Generation (RAG) architecture can be used.

Documents are converted into embeddings and stored in a vector database.

When a user asks a question, the system retrieves relevant information and provides it as context to the LLM.

This helps the model generate answers grounded in the available knowledge base.

### 7. Response Processing

The generated response can be checked, formatted, and filtered before being returned to the user.

This stage can also include output validation and safety checks.

### 8. Conversation Memory

Conversation memory maintains relevant information from previous messages.

It helps the chatbot understand follow-up questions and maintain conversational continuity.

### 9. Monitoring and Security

Security and monitoring are important when deploying an LLM-based application.

Important measures include:

- Input validation
- Prompt injection detection
- Sensitive information protection
- Authentication and authorization
- Rate limiting
- Output filtering
- Logging and monitoring
- Protection against unauthorized data access

### High-Level Workflow

User
  |
  v
Frontend / Chat Interface
  |
  v
Backend API (FastAPI)
  |
  v
Input Validation and Security
  |
  v
Prompt Construction
  |
  v
Knowledge Retrieval (Optional RAG)
  |
  v
Large Language Model
  |
  v
Response Validation
  |
  v
User

### Example Use Case

Consider a college support chatbot.

A student asks: "What is the admission procedure?"

The backend receives the question and searches the college documents using a retrieval system.

The relevant admission information is passed to the LLM along with the user's question.

The LLM generates a response using the retrieved information, and the chatbot displays it to the student.

### Conclusion

Building an LLM-based chatbot requires more than connecting an application to a language model API. It involves backend development, prompt engineering, knowledge retrieval, conversation management, security, and monitoring.

A well-designed architecture should be scalable, secure, maintainable, and capable of producing reliable responses.
