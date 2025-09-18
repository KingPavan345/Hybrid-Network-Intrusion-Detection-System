# HNIDS-Flask: Hybrid Network Intrusion Detection System

[![Python](https://img.shields.io/badge/Python-3.12%2B-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.0%2B-green.svg)](https://flask.palletsprojects.com)
[![Machine Learning](https://img.shields.io/badge/ML-Random%20Forest-orange.svg)](https://scikit-learn.org)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## Abstract

This research presents the development and implementation of a Hybrid Network Intrusion Detection System (HNIDS) utilizing machine learning algorithms for real-time network security monitoring. The system combines signature-based detection with anomaly-based approaches through supervised machine learning models, specifically Random Forest classifiers, to identify and classify network intrusions with improved accuracy and reduced false positive rates.

## Introduction

Network security has become increasingly critical as cyber threats continue to evolve in sophistication and frequency. Traditional signature-based intrusion detection systems, while effective against known attacks, struggle with zero-day exploits and novel attack vectors. This implementation addresses these limitations by incorporating machine learning techniques that can identify anomalous network behavior patterns.

The HNIDS-Flask system provides a comprehensive solution that integrates real-time packet capture, feature extraction, machine learning-based classification, and a web-based management interface for security analysts and network administrators.

## System Features

### Core Functionality
- **Real-time Packet Capture**: Implemented using Scapy library for live network traffic monitoring
- **Machine Learning-based Threat Detection**: Employs Random Forest algorithms for anomaly detection and classification
- **Network Flow Analysis**: Integration with CICFlowMeter for comprehensive flow feature extraction
- **Role-based Access Control**: Multi-tier authentication system supporting NetworkUser and SystemAdmin roles
- **Incident Management**: Comprehensive reporting and tracking system for security events
- **Data Analysis Interface**: Web-based CSV upload and analysis with interactive visualization

### Advanced System Capabilities
- **Automated Processing Pipeline**: End-to-end workflow from packet capture to threat classification
- **Modular System Architecture**: Flask Blueprint-based design for maintainability and extensibility
- **Comprehensive Audit Logging**: Detailed system activity logging with rotation support
- **Database Integration**: MySQL backend for persistent storage of user data and security reports
- **Cross-platform Compatibility**: Responsive web interface supporting multiple device types

## System Architecture

```
HNIDS-Flask/
├── app.py                 # Flask application factory
├── config.py             # Configuration management
├── database.py           # Database connection utilities
├── Packet-Capture.py     # Network packet capture module
├── routes/               # Modular route handlers
│   ├── auth_routes_file.py    # Authentication & authorization
│   ├── traffic_routes.py      # Traffic analysis & ML processing
│   └── user_routes_file.py    # User dashboard management
├── templates/            # Jinja2 HTML templates
├── Final-Model-Files/    # Pre-trained ML models & scalers
├── CICFlowmeter/        # Network flow analysis tool
└── logs/                # System logs directory
```

## Technology Stack

The system implementation utilizes a comprehensive technology stack designed for scalability, maintainability, and research reproducibility.

### Backend Infrastructure
- **Flask Framework**: Lightweight WSGI web application framework with modular Blueprint architecture
- **MySQL Database**: Relational database management system for persistent storage of user credentials and incident reports
- **Scapy Library**: Advanced packet manipulation and network analysis library for real-time traffic capture
- **Scikit-learn Framework**: Machine learning library providing Random Forest implementation and preprocessing utilities
- **Pandas/NumPy**: Data manipulation and numerical computation libraries for efficient data processing

### Frontend Implementation
- **Bootstrap Framework**: Responsive CSS framework ensuring cross-device compatibility
- **Jinja2 Template Engine**: Server-side template rendering for dynamic content generation
- **JavaScript**: Client-side scripting for enhanced user interaction and data visualization

### Machine Learning Components
- **Random Forest Classifier**: Ensemble learning method serving as the primary threat detection algorithm
- **MinMax Scaler**: Feature normalization technique ensuring optimal model performance
- **CICFlowMeter**: Network flow analysis tool for comprehensive feature extraction from packet captures
- **Joblib**: Efficient serialization library for model persistence and deployment

## Quick Start

**New to this project?** See [SETUP.md](SETUP.md) for a quick setup guide!

## Installation and Configuration

### System Requirements
- Python 3.12 or higher
- MySQL Server 8.0 or compatible version
- WinPcap (Windows environments) or tcpdump (Linux/Unix environments)
- Administrator/root privileges for network packet capture operations
- Minimum 4GB RAM for optimal machine learning model performance
- Network interface card supporting promiscuous mode

### Installation Procedure

1. **Repository Acquisition**
   ```bash
   git clone https://github.com/KingPavan345/Hybrid-Network-Intrusion-Detection-System.git
   cd HNIDS-Flask
   ```

2. **Dependency Installation**
   ```bash
   pip install -r requirements.txt
   ```

   **Quick Setup (Recommended)**
   For an automated setup process, run:
   ```bash
   python setup.py
   ```
   This script will guide you through creating the configuration file and testing your setup.

   **Manual Setup (Alternative)**
   If you prefer to configure manually, continue with the steps below.

3. **Database Configuration**
   ```sql
   CREATE DATABASE NetworkIDS;
   USE NetworkIDS;
   
   CREATE TABLE Users (
       id INT AUTO_INCREMENT PRIMARY KEY,
       Name VARCHAR(100) NOT NULL,
       Email VARCHAR(100) UNIQUE NOT NULL,
       Username VARCHAR(50) UNIQUE NOT NULL,
       Password VARCHAR(255) NOT NULL,
       Exper VARCHAR(100),
       Role ENUM('NetworkUser', 'SystemAdmin') DEFAULT 'NetworkUser'
   );
   
   CREATE TABLE Reports (
       id INT AUTO_INCREMENT PRIMARY KEY,
       user_id INT,
       report_text TEXT NOT NULL,
       timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
       FOREIGN KEY (user_id) REFERENCES Users(id)
   );
   ```

4. **System Configuration**
   
   **Create Configuration File:**
   ```bash
   # Copy the configuration template
   copy config.sample.py config.py
   # On Linux/Mac: cp config.sample.py config.py
   ```
   
   **Configure Database Settings:**
   Edit the newly created `config.py` file and update the following parameters:
   ```python
   # Generate a secure secret key (run this command to generate one):
   # python -c "import secrets; print(secrets.token_hex(32))"
   SECRET_KEY = "your_generated_secret_key_here"
   
   DB_CONFIG = {
       "host": "localhost",
       "user": "your_mysql_username",
       "password": "your_mysql_password", 
       "database": "NetworkIDS"
   }
   ```
   
   **Important Security Notes:**
   - The `config.py` file is excluded from version control for security
   - Never commit database credentials or secret keys to the repository
   - Use a strong, randomly generated SECRET_KEY for production deployments

5. **Application Deployment**
   ```bash
   python app.py
   ```

## Operational Procedures

### Authentication and Access Control
The system implements a role-based access control mechanism supporting two distinct user categories:
- **NetworkUser**: Standard privileges for monitoring and reporting network activities
- **SystemAdmin**: Administrative privileges including system configuration and comprehensive report management

Users access the system through a web interface at `http://localhost:5000` following standard authentication procedures.

### Network Traffic Capture
The packet capture module utilizes the Scapy library to perform real-time network monitoring. Users can configure:
- Target network interface selection (default: primary wireless interface)
- Capture duration parameters
- Output file specifications for PCAP storage

### Traffic Analysis Workflow
1. PCAP file upload to the analysis subsystem
2. Automated processing through CICFlowMeter for feature extraction
3. Generation of structured CSV datasets containing network flow characteristics

### Machine Learning-based Threat Detection
The threat detection subsystem processes network flow data through:
1. Data preprocessing and normalization using MinMax scaling
2. Feature vector generation from network flow characteristics
3. Classification using pre-trained Random Forest models
4. Confidence score calculation and result visualization

### Incident Management System
The reporting subsystem enables:
- User-initiated suspicious activity reporting
- Administrative review and incident tracking
- Comprehensive audit trail maintenance for forensic analysis

## Machine Learning Methodology

### Data Processing Pipeline

The machine learning pipeline implements a systematic approach to network intrusion detection:

1. **Raw Data Acquisition**: Network packets are captured in real-time using the Scapy framework, preserving complete protocol information for subsequent analysis.

2. **Feature Engineering**: The CICFlowMeter tool processes captured PCAP files to extract over 80 statistical and temporal features from network flows, including:
   - Flow duration and packet statistics
   - Inter-arrival time analysis
   - Forward and backward packet characteristics
   - Protocol-specific features
   - Statistical measures (mean, std, min, max) of packet sizes and timing

3. **Data Preprocessing**: Comprehensive data cleaning procedures including:
   - Removal of infinite and null values
   - Feature normalization using MinMax scaling techniques
   - Handling of categorical variables through appropriate encoding methods

4. **Classification Algorithm**: The Random Forest ensemble method provides robust classification through:
   - Multiple decision tree aggregation
   - Inherent feature importance ranking
   - Resistance to overfitting through bootstrap aggregation
   - Class balancing mechanisms to handle imbalanced datasets

5. **Result Interpretation**: Classification outputs include probability scores and feature importance metrics for security analyst review.

### Model Specifications

- **Primary Algorithm**: Random Forest Classifier with bootstrap sampling
- **Feature Space**: 80+ dimensional network flow characteristics
- **Preprocessing Method**: MinMax normalization ensuring feature scaling between [0,1]
- **Model Persistence**: Joblib serialization enabling efficient model deployment and version control
- **Performance Metrics**: Accuracy, precision, recall, and F1-score evaluation on test datasets

## Security Architecture

The system implements comprehensive security measures across multiple layers:

**Access Control Framework**: Multi-tier role-based access control (RBAC) system providing granular permission management for NetworkUser and SystemAdmin roles.

**Authentication Security**: Session-based authentication with secure credential storage and session timeout mechanisms.

**Input Validation**: Comprehensive server-side validation and sanitization of all user inputs to prevent injection attacks and ensure data integrity.

**Audit Trail System**: Detailed logging of all system activities including user actions, system events, and security-relevant operations.

**Database Security**: Implementation of parameterized SQL queries preventing injection vulnerabilities, along with connection pooling and transaction management.

## Technical Implementation Details

### Software Engineering Approach

**Modular Architecture**: The system employs Flask Blueprint architecture ensuring clean separation of concerns across authentication, traffic analysis, and user management modules.

**Scalability Considerations**: Design patterns facilitate horizontal scaling and feature extension through well-defined interfaces and dependency injection.

**Error Handling and Reliability**: Comprehensive exception management with graceful degradation and detailed error reporting for system administrators.

**Code Quality Assurance**: Implementation follows PEP 8 standards and employs consistent design patterns throughout the codebase.

### Data Science and Machine Learning Integration

**End-to-End Data Pipeline**: Complete automation from raw packet capture through feature extraction to final threat classification with minimal human intervention.

**Model Deployment Strategy**: Production-ready model integration using joblib serialization ensuring version control and rollback capabilities.

**Advanced Feature Engineering**: Sophisticated network flow analysis incorporating temporal, statistical, and protocol-specific characteristics for enhanced detection accuracy.

**Real-time Processing Optimization**: Efficient data structures and algorithms enabling low-latency processing of high-volume network traffic.

### System Design Principles

**Database Architecture**: Normalized relational schema optimized for query performance and data integrity maintenance.

**User Interface Design**: Responsive web interface accommodating both technical security analysts and administrative users.

**Performance Engineering**: Optimized data processing pipelines with memory-efficient algorithms and caching strategies.

**Cross-platform Deployment**: Compatible deployment across Windows and Linux environments with minimal configuration changes.

## System Validation

### Performance Metrics
- Processing throughput: Real-time analysis of network flows
- Detection accuracy: Evaluated using standard intrusion detection datasets
- System latency: Sub-second response times for threat classification
- Resource utilization: Memory and CPU efficiency monitoring

### Testing Framework
- Unit testing for individual system components
- Integration testing for end-to-end workflow validation
- Security testing including penetration testing and vulnerability assessment
- Performance testing under various network load conditions

## Future Research Directions

**Advanced Machine Learning**: Integration of deep learning architectures including recurrent neural networks (RNNs) and convolutional neural networks (CNNs) for enhanced pattern recognition capabilities.

**Real-time Analytics**: Implementation of streaming analytics using Apache Kafka and Apache Spark for large-scale network monitoring.

**API Development**: RESTful API implementation enabling integration with existing security information and event management (SIEM) systems.

**Containerization Strategy**: Docker-based deployment for improved scalability and environment consistency.

**Cloud-Native Architecture**: Migration to cloud-based infrastructure supporting elastic scaling and distributed processing.

**Mobile Interface Development**: Cross-platform mobile application for remote monitoring and incident response.

## Contributing to the Research

Contributions to this research project are welcome through the following process:

1. Fork the repository to create a personal development branch
2. Implement feature enhancements or bug fixes following established coding standards
3. Ensure comprehensive testing of all modifications
4. Submit pull requests with detailed documentation of changes
5. Participate in code review process for quality assurance

## Licensing

This research implementation is released under the MIT License, enabling academic and commercial use while maintaining attribution requirements. Refer to the LICENSE file for complete terms and conditions.

## Author Information

**Principal Investigator**: Pavan Sai Kappiri  
**Professional Profile**: [LinkedIn](https://www.linkedin.com/in/pavan-sai-kappiri-psk/)  
**Research Focus**: Network Security, Machine Learning, Cybersecurity Automation  
**Technical Specialization**: Full-Stack Development, Data Science, Intrusion Detection Systems

## Acknowledgments and References

This research builds upon several foundational technologies and frameworks:

**CICFlowMeter**: Canadian Institute for Cybersecurity's network flow analysis tool providing comprehensive feature extraction capabilities for network traffic analysis.

**Scikit-learn Framework**: Comprehensive machine learning library enabling efficient implementation and evaluation of classification algorithms.

**Flask Web Framework**: Lightweight WSGI framework facilitating rapid development of web-based applications with modular architecture support.

**Bootstrap Framework**: Open-source CSS framework ensuring responsive design and cross-platform compatibility.

## Research Impact

This implementation contributes to the cybersecurity research domain by providing:
- Open-source intrusion detection system with modern machine learning integration
- Comprehensive documentation enabling reproducible research
- Modular architecture supporting extension and customization for specific research needs
- Real-world application demonstrating practical deployment of academic concepts

---

*This research project demonstrates the integration of machine learning techniques with network security applications, providing a foundation for further academic and industrial research in cybersecurity automation.*
