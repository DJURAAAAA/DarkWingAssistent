# 🤖 DarkWing Assistant

**DarkWing Assistant** is a personal desktop assistant built with **C# WPF** and **Python**. The project combines a graphical desktop interface with a Python-based command-processing backend.

The project is currently in **Beta** and focuses on desktop automation, application control, file management, voice commands, and structured command processing.

---

## ✨ Features

### 🖥️ Desktop Application

* Built with **C# and WPF**
* Interactive graphical user interface
* Event-driven application architecture
* Communication between the C# frontend and Python backend

### 🤖 Command Processing

DarkWing currently uses a **structured command-based system**.

Supported commands are designed around a single requested action, for example:

```text
Hi DarkWing, move file1 to Desktop
```

The current parser does not yet support combining multiple independent requests into one command.

For example, this is currently outside the supported command structure:

```text
Hi DarkWing, move file1 to Desktop and find my favorite song
```

This limitation is intentional in the current Beta architecture and provides a foundation for future natural-language intent processing.

### 🎙️ Voice Commands

DarkWing supports voice-based commands in addition to text-based interaction.

The voice system uses speech recognition to convert spoken commands into text that can be processed by the Python backend.

> Voice recognition may occasionally require the command to be repeated.

### 🖥️ Application Control

DarkWing can interact with desktop applications, including:

* Opening applications
* Closing applications
* Launching supported programs
* Executing application-related commands

### 📁 File Management

DarkWing provides basic file-management functionality, including:

* Moving files
* Working with directories
* Creating and managing file paths
* Executing basic file operations through commands

Example:

```text
Hi DarkWing, move file1 to Desktop
```

### 📂 Directory Management

The assistant can perform basic operations involving directories and paths.

This functionality is implemented through the Python backend and connected to the C# interface.

### 🧮 Calculator

DarkWing supports calculation commands.

The current implementation uses the system calculator application for calculations rather than implementing a dedicated mathematical engine.

This provides a simple way to execute calculation requests while keeping the assistant focused on desktop automation.

### 🔎 Search

The Python backend contains several search-related modules for different types of searches, including:

* Image search
* Music search
* Text search
* Video search
* General search

---

## 🏗️ Architecture

DarkWing is separated into two main components:

```text
DarkWingAssistent/
│
├── DarkWing aplication/
│   └── DarkWingAssistant/
│       └── C# WPF Application
│
├── Jarvis/
│   ├── commandsBasic.py
│   ├── listenBOT.py
│   ├── listen_speak.py
│   ├── main.py
│   ├── programs.py
│   ├── unlock.py
│   │
│   ├── file_manager/
│   │
│   └── search/
│
└── .gitignore
```

### C# WPF Frontend

The C# application is responsible for the graphical user interface and user interaction.

It communicates with the Python backend and displays the assistant's responses.

### Python Backend

The Python backend handles the assistant's core functionality, including:

* Command processing
* File management
* Application control
* Search functionality
* Voice input
* Command execution

This separation allows the graphical interface and assistant logic to evolve independently.

---

## 🔌 C# ↔ Python Communication

One of the main technical aspects of the project is the communication between the **C# WPF application** and the **Python backend**.

The architecture separates:

```text
C# WPF
   │
   │ User interaction
   ▼
Python Backend
   │
   ├── Command Processing
   ├── File Management
   ├── Application Control
   ├── Search
   └── Voice Recognition
```

This approach allows the Python side to handle assistant logic while C# manages the desktop interface.

---

## 🛠️ Technologies

### Frontend

* **C#**
* **WPF**
* **XAML**
* .NET

### Backend

* **Python**
* Python standard libraries
* Speech recognition
* File-system APIs

### Project Concepts

* Object-Oriented Programming
* Event-driven programming
* Client/backend communication
* Command parsing
* File-system automation
* Desktop application development
* Modular Python architecture

---

## 🎙️ Example Commands

Some examples of the type of commands DarkWing currently supports:

```text
Hi DarkWing, open calculator
```

```text
Hi DarkWing, close calculator
```

```text
Hi DarkWing, move file1 to Desktop
```

```text
Hi DarkWing, search for ...
```

Commands should currently represent **one main action at a time**.

---

## ⚠️ Current Limitations

DarkWing is a **Beta project**, so several limitations are currently known.

### Structured Commands

The current command parser does not fully understand natural language.

It works best with predefined command structures.

```text
Move file1 to Desktop
```

is supported more reliably than:

```text
Could you please move file1 to my Desktop and then find
the song I was listening to yesterday?
```

### Multiple Actions

Multiple independent actions cannot currently be reliably combined into a single request.

### Voice Recognition

Voice commands may occasionally need to be repeated before being correctly recognized.

### Calculator

The calculator functionality currently relies on opening the system calculator instead of using an integrated calculation engine.

---

## 🚀 Future Improvements

Planned improvements include:

* [ ] Natural-language intent detection
* [ ] Multi-step command execution
* [ ] Better contextual understanding
* [ ] Improved voice recognition
* [ ] Conversation context
* [ ] Integrated calculator engine
* [ ] More advanced file-management operations
* [ ] Expanded application control
* [ ] More intelligent command interpretation
* [ ] Improved error handling
* [ ] More modular assistant architecture

The long-term goal is to evolve DarkWing from a structured command-based desktop assistant into a more capable **AI-powered personal desktop assistant**.

---

## 📌 Project Status

**Status:** 🟡 Beta

DarkWing is an ongoing personal development project focused on learning and experimenting with:

* Desktop application development
* C# and WPF
* Python automation
* Software architecture
* Voice interfaces
* AI-assisted development
* Cross-language application communication

---

## 👨‍💻 Author

**Djura Liska**

GitHub: [@DJURAAAAA](https://github.com/DJURAAAAA)

---

## 📄 License

This project is currently intended as a personal learning and development project.
