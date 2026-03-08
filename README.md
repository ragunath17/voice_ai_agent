###
Real-Time Multilingual Voice AI Agent for Appointment Scheduling
Overview

This project implements a Real-Time Multilingual Voice AI Agent designed to automate appointment scheduling for clinics or hospitals. The system can understand user requests, detect language automatically, manage scheduling tasks, and respond conversationally.

The agent supports appointment booking, rescheduling, cancellation, and availability checks while maintaining conversational context across interactions.

The system architecture follows a modular design consisting of:

Conversational AI Agent

Scheduling Logic

Memory System

Voice Processing Pipeline

Multilingual Support

The goal is to demonstrate how AI-powered assistants can improve healthcare appointment management through natural interaction.

Features
Appointment Management

The system supports the complete appointment lifecycle:

Book appointments with doctors

Check doctor availability

Reschedule existing appointments

Cancel appointments

Prevent double booking

The scheduling engine validates requests and ensures that time slots are not conflicting.

Multilingual Capability

The agent automatically detects the language of the user input and responds accordingly.

##
Supported languages:

English

Hindi

Tamil

Language detection is implemented using the langdetect library, allowing the system to interact naturally with users across different languages.

AI Agent

The conversational agent is responsible for:

Understanding user intent

Extracting relevant information

Executing scheduling tools

Managing conversation context

The agent processes user input and determines the correct action such as booking or canceling an appointment.

Memory System

The system uses two types of memory to maintain conversation context.

Session Memory

Session memory stores temporary conversation information during an interaction.

##
Example:

Selected doctor

Preferred appointment time

Current conversation state

Persistent Memory

Persistent memory stores long-term information such as:

Appointment history

Previously selected doctors

User interaction records

This allows the system to maintain continuity across multiple interactions.

Voice Processing Pipeline

The system supports a voice interaction pipeline which converts speech to text, processes the request, and generates spoken responses.

Pipeline flow:

User Voice → Speech-to-Text → AI Agent → Scheduling System → Text Response → Text-to-Speech → Audio Response

Components used:

Speech-to-Text: Whisper-based transcription

Text-to-Speech: gTTS

Backend API: FastAPI

This architecture allows the system to function as a voice-based assistant.

Scheduling Engine

The scheduling module handles all appointment-related logic.

Responsibilities include:

Checking doctor availability

Preventing scheduling conflicts

Managing booking records

Handling cancellations and rescheduling

The system ensures that multiple users cannot book the same time slot simultaneously.

Outbound Campaign Mode

The system design also includes support for outbound campaigns such as appointment reminders.

Examples:

Appointment confirmation calls

Reminder notifications

Follow-up calls after visits

A scheduler service can trigger these campaigns and use the same AI agent to interact with patients.

###
System Architecture

The architecture consists of multiple components working together.

Core components:

User Input (Voice or Text)
↓
Speech-to-Text
↓
Language Detection
↓
AI Agent
↓
Tool Execution Layer
↓
Scheduling Engine
↓
Memory System
↓
Response Generation
↓
Text-to-Speech
↓
User Output

The modular design ensures that each component can be improved or scaled independently.

###
Project Structure
VOICE_AI_AGENT
│
├── agent
│   ├── agent.py
│   └── tools.py
│
├── backend
│   └── main.py
│
├── memory
│   ├── session_memory.py
│   └── persistent_memory.py
│
├── scheduler
│   └── appointment_engine.py
│
├── services
│   ├── language_detection.py
│   ├── voice_service.py
│   └── campaign_service.py
│
├── venv
└── README.md


Performance

The system is designed for low latency interaction.

Performance goals:

Response time under 450 ms

Efficient API processing

Lightweight agent logic

Latency monitoring is implemented in the backend to track system performance.

Technologies Used

Backend Framework
FastAPI

Programming Language
Python

Speech Recognition
Whisper

Text-to-Speech
gTTS

Language Detection
langdetect

Architecture
Modular AI agent design

Example Interaction

User:
Book appointment with cardiologist at 10

Agent:
Your appointment has been successfully booked.

User:
Cancel my appointment

Agent:
Your appointment has been cancelled.

User (Tamil):
எனக்கு மருத்துவரை பார்க்க வேண்டும்

Agent:
நீங்கள் எந்த மருத்துவரை பார்க்க விரும்புகிறீர்கள்?

Future Improvements

The following improvements can enhance the system further:

Real-time voice streaming using WebSockets

Integration with telephony providers (Twilio, Exotel)

LLM-based intent detection

Database integration for large-scale deployments

Advanced slot recommendation algorithms

###
Conclusion

This project demonstrates a multilingual AI-driven voice assistant for healthcare appointment scheduling. The system combines conversational AI, scheduling logic, memory management, and voice processing to provide a seamless interaction experience.

The modular architecture ensures scalability and allows integration with real-world telephony and healthcare systems.