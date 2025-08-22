# 🤖 AI Agent SDK - Complete Assignment Suite

[![OpenAI Agent SDK](https://img.shields.io/badge/OpenAI-Agent%20SDK-green.svg)](https://github.com/openai/openai-agent-sdk)
[![Gemini API](https://img.shields.io/badge/Google-Gemini%20API-blue.svg)](https://ai.google.dev/)
[![Python](https://img.shields.io/badge/Python-3.12-yellow.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-red.svg)](LICENSE)

> **A comprehensive collection of AI agent implementations showcasing advanced features of OpenAI's Agent SDK integrated with Google's Gemini API**

## 📋 Table of Contents

- [Overview](#overview)
- [Assignment 1: Custom Web Search Tool](#assignment-1-custom-web-search-tool)
- [Assignment 2: Guardrail Implementation](#assignment-2-guardrail-implementation)
- [Assignment 3: Dynamic Instructions](#assignment-3-dynamic-instructions)
- [Assignment 4: Smart Customer Support Bot](#assignment-4-smart-customer-support-bot)
- [Installation & Setup](#installation--setup)
- [Usage Examples](#usage-examples)
- [Project Structure](#project-structure)
- [Technologies Used](#technologies-used)
- [Features Showcase](#features-showcase)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This repository contains a comprehensive suite of AI agent implementations built using **OpenAI's Agent SDK** with **Google Gemini API** integration. Each assignment demonstrates different aspects of modern AI agent development, from web search capabilities to sophisticated customer support systems.

### 🚀 Key Highlights

- **Multi-API Integration**: Seamless integration of Tavily, Serper, and Gemini APIs
- **Advanced Guardrails**: Input/output filtering with political content blocking
- **Dynamic Instructions**: Context-aware agent behavior adaptation
- **Professional E-commerce Bot**: Complete customer support solution for Pakistani fashion brand
- **Error Handling**: Robust fallback mechanisms and error management
- **Real-world Applications**: Production-ready implementations

---

## 📊 Assignment 1: Custom Web Search Tool

### 🎯 **Objective**
Develop a sophisticated web search tool using multiple APIs with intelligent fallback mechanisms.

### ✨ **Features**
- **Primary Search**: Tavily API integration for comprehensive web search
- **Fallback Mechanism**: Serper API as backup search provider
- **Specialized Tools**: Dedicated news headlines extraction
- **AI Agent Integration**: Seamless tool integration with agent workflows

### 🛠️ **Implementation Highlights**
```python
# Dual API approach for maximum reliability
@function_tool
def search_web_tavily(query: str) -> str:
    # Primary search implementation
    
@function_tool  
def search_web_serper(query: str) -> str:
    # Fallback search implementation
    
@function_tool
def get_news_headlines(query: str) -> str:
    # Specialized news extraction
```

### 🔧 **Technical Stack**
- **Tavily API**: Primary search provider
- **Serper API**: Backup search functionality  
- **OpenAI Agent SDK**: Agent framework
- **Google Gemini**: Language model integration

---

## 🛡️ Assignment 2: Guardrail Implementation

### 🎯 **Objective**
Implement comprehensive input and output guardrails to ensure safe and appropriate AI responses.

### ✨ **Features**
- **Input Guardrails**: Mathematics query validation
- **Output Guardrails**: Political content filtering
- **Content Blocking**: Automatic filtering of political figures and topics
- **Safe Responses**: Ensures appropriate AI behavior

### 🛠️ **Implementation Highlights**
```python
@guardrail
def input_math_filter(query: str) -> bool:
    # Validates mathematical content
    
@guardrail  
def output_political_filter(response: str) -> str:
    # Blocks political references and topics
```

### 🔒 **Security Features**
- **Real-time Content Filtering**
- **Political Content Detection**
- **Inappropriate Content Blocking**
- **Safe Response Generation**

---

## 🏨 Assignment 3: Dynamic Instructions

### 🎯 **Objective**
Transform static agent instructions into dynamic, context-aware responses using hotel booking scenarios.

### ✨ **Features**
- **Multi-Hotel Support**: Manages multiple hotel properties
- **Dynamic Context**: Context-aware information retrieval
- **Intelligent Matching**: Smart hotel selection based on queries
- **Scalable Architecture**: Easily extensible to more properties

### 🛠️ **Implementation Highlights**
```python
# Hotel class system
class Hotel:
    def __init__(self, name, location, amenities, pricing):
        # Hotel property definition

# Dynamic instruction generation
def generate_dynamic_instructions(hotels_data: dict) -> str:
    # Context-aware instruction creation
```

### 🏗️ **Architecture**
- **Object-Oriented Design**: Clean hotel class implementation
- **Dictionary Management**: Efficient hotel instance storage
- **Dynamic Instruction Generation**: Context-sensitive responses
- **Modular Structure**: Separate file organization

---

## 🛍️ Assignment 4: Smart Customer Support Bot

### 🎯 **Objective**
Create a comprehensive customer support system for a Pakistani fashion e-commerce brand specializing in traditional suits.

### ✨ **Features**

#### 🤖 **Bot Agent Capabilities**
- **Order Status Tracking**: Real-time order information retrieval
- **Company Information**: Comprehensive brand details
- **FAQ Handling**: Automated responses to common queries
- **Product Information**: Detailed suit collections and sizing

#### 👨‍💼 **Human Agent (Partnership Hub)**
- **Franchise Opportunities**: Business expansion support
- **Influencer Partnerships**: Collaboration management
- **Wholesale Inquiries**: Bulk order processing
- **Dropshipping Programs**: Seller onboarding
- **Consultation Scheduling**: Meeting coordination

### 🛠️ **Implementation Highlights**

#### **Advanced Function Tools**
```python
@function_tool(is_enabled=True)
def get_order_status(order_id: str) -> dict:
    # Order tracking with error handling
    
@function_tool(error_function=handle_partnership_error)
def check_eligibility(partnership_type: str) -> dict:
    # Partnership eligibility verification
```

#### **Sophisticated Database System**
- **Order Database**: Comprehensive order tracking
- **Product Catalog**: Complete suit collections
- **Partnership Records**: Business opportunity management
- **Customer Profiles**: User preference storage

### 🎨 **Brand Identity: "Soan Suture"**
- **Specialty**: Premium Pakistani suits and traditional wear
- **Target Market**: Fashion-conscious customers seeking authentic designs
- **Product Range**: Wedding suits, casual wear, formal attire
- **Geographic Focus**: Pakistan and international Pakistani community

### 🔧 **Technical Features**
- **Guardrail Integration**: Content safety and appropriateness
- **Agent Handoff**: Seamless bot-to-human transitions
- **Model Settings**: Advanced tool choice and metadata usage
- **Error Handling**: Comprehensive error management
- **Sentiment Analysis**: Negative sentiment detection for escalation

---

## 🚀 Installation & Setup

### **Prerequisites**
```bash
Python 3.12
OpenAI Agent SDK
Google Gemini API access
Tavily API key
Serper API key
```

### **Installation Steps**

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/ai-agent-assignments.git
cd ai-agent-assignments
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Environment Configuration**
```bash
# Create .env file
cp .env.example .env

# Add your API keys
GEMINI_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key  
SERPER_API_KEY=your_serper_api_key
OPENAI_API_BASE=your_base_url
```

4. **Run assignments**
```bash
# Assignment 1: Web Search Tool
uv run main.py

# Assignment 2: Guardrails
uv run main.py

# Assignment 3: Dynamic Instructions  
python assignment3/hotel_assistant.py

# Assignment 4: Customer Support Bot
uv run main.py
```

---

## 💡 Usage Examples

### **Web Search Agent**
```python
from assignment1.web_search_agent import SearchAgent

agent = SearchAgent()
result = agent.search("latest AI developments 2024")
```

### **Customer Support Bot**
```python
from assignment4.customer_support_bot import CustomerSupportAgent

bot = CustomerSupportAgent()
response = bot.handle_query("What's my order status for ORDER-123?")
```

### **Hotel Booking Assistant**
```python
from assignment3.hotel_assistant import HotelAgent

hotel_agent = HotelAgent()
recommendation = hotel_agent.find_hotel("luxury hotel in Karachi")
```

---

## 📁 Project Structure

```
ai-agent-assignments/
│
├── assignment1/
│   ├── web_search.py
│   ├── main.py
│   
│
├── assignment_2/
│   ├── main.py.py
│   
│   
│
├── assignment_3/
│   ├── hotel_details.py
│   ├── main.py.py
│   
│
├── assignment_4/
│   ├── main.py
│   |
│   |
│   ├── data/
│   │   ├── bussiness_data.py
│   │   
│   │   
│   └── tools/
│       ├── faq_tool.py
│       └── human_agent_tool.py
│
|
├── .env.example
└── README.md
```

---

## 🛠️ Technologies Used

| Technology | Purpose | Version |
|------------|---------|---------|
| **OpenAI Agent SDK** | AI Agent Framework | Latest |
| **Google Gemini API** | Language Model | v1.0 |
| **Tavily API** | Primary Web Search | v1.0 |
| **Serper API** | Backup Search | v1.0 |
| **Python** | Core Language | 3.8+ |
| **Pydantic** | Data Validation | 2.0+ |
| **AsyncIO** | Async Operations | Built-in |
| **UV** | Package Manager | 0.7.0

---

## ⭐ Features Showcase

### 🎯 **Advanced Agent Capabilities**
- ✅ Multi-API Integration
- ✅ Intelligent Fallback Systems  
- ✅ Context-Aware Responses
- ✅ Real-time Data Processing
- ✅ Error Handling & Recovery
- ✅ Content Safety Guardrails


---

## 🚧 Future Enhancements

- [ ] **Logging System**: Comprehensive activity tracking
- [ ] **Analytics Dashboard**: Performance metrics and insights
- [ ] **Multi-language Support**: Urdu and English integration
- [ ] **Advanced Sentiment Analysis**: Enhanced emotion detection
- [ ] **Voice Integration**: Speech-to-text capabilities
- [ ] **Mobile App Integration**: Cross-platform support

---

## 🤝 Contributing

We welcome contributions! Please follow these guidelines:

1. **Fork the repository**
2. **Create feature branch** (`git checkout -b feature/AmazingFeature`)
3. **Commit changes** (`git commit -m 'Add AmazingFeature'`)
4. **Push to branch** (`git push origin feature/AmazingFeature`)
5. **Open Pull Request**

### **Code Standards**
- Follow PEP 8 style guidelines
- Include comprehensive docstrings
- Add unit tests for new features
- Update documentation as needed

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Taha Khan**

---

## 📞 Support & Contact

- **Email**: tahakhalid317@gmail.com

---

### ⭐ **Star this repository if it helped you!** ⭐

**Made with ❤️ by Taha Khan**

