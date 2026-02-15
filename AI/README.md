<div align="center">
<img width="1200" height="475" alt="GHBanner" src="https://github.com/user-attachments/assets/0aa67016-6eaf-458a-adb2-6e31a0763ed6" />
</div>

# OmniVeroBrix - The Sovereign Cockpit & Municipal Bond Intelligence Engine

This is a unified cockpit for lawful remedy generation, AI-powered document analysis, and deep municipal bond research. It is designed to provide a comprehensive toolkit for navigating the commercial-legal landscape, grounded in black-letter law and professional, data-driven analysis.

The system is built on a clear philosophy: accountability through paperwork, adherence to lawful process, and a rejection of frivolous or extremist arguments. Please see the **"Guiding Principles"** within the application for a full explanation of the operational framework.

## Core Features

### 🏛️ Sovereign Cockpit

*   **Persona Manager:** Distinguish between the Natural Person (Principal) and the Legal Entity (Agent/Trust) to create a jurisdictional firewall.
*   **JARVIS Document Parser:** An AI-powered engine to analyze legal and financial documents, extracting key data points.
*   **Endorsement Studio:** Cryptographically sign and bundle documents with endorsements or allonges.
*   **Remedy Tracker:** Manage multi-step administrative remedy processes, from conditional acceptance to default.
*   **Lawful Scripts Library:** A collection of verbal templates for asserting rights and navigating processes in court or over the phone.
*   **Document Drafter:** Generate legal documents from a library of templates, including jurisdictional challenges and commercial notices.
*   **Secure Vault:** An archive for all generated instruments, personas, and remedy processes.
*   **Mission Navigator:** A tool to guide you through complex, multi-step legal "missions" composed of individual remedy processes.
*   **Topic Explorer:** A thematic knowledge hub to explore legal concepts, scripts, templates, and maxims.

### 📊 Municipal Bond Intelligence

*   **Unified Search:** A dedicated dashboard to search for municipal bonds across multiple (placeholder) data sources like EMMA, Fidelity, and Bloomberg.
*   **Intelligence Engine:** A backend service that enriches bond data with:
    *   **CUSIP Prefix Resolution:** Identifies the 6-digit CUSIP prefix from an issuer's name.
    *   **Bond Type Classification:** Automatically categorizes bonds (e.g., Hospital Revenue, GO).
    *   **Era-Based Analysis:** Analyzes bond issuance patterns for any given year.
    *   **State File Number Correlation:** A framework for correlating State File Numbers to CUSIP serial numbers.
*   **FOIA Generator:** A tool to generate Freedom of Information Act (FOIA) requests for tracing the commercial paper associated with a court case.

## Technical Architecture

The application is a sophisticated, multi-component system:

*   **Frontend:** A React 19 application built with Vite and TypeScript, using Tailwind CSS for styling. This is the main user interface.
*   **Backend:** A Node.js server using Express and TypeScript. It provides APIs for the Bond Intelligence engine and other services.
*   **Python Agent (f13):** A powerful, autonomous agent built with Python. It provides the core AI capabilities, including the Retrieval-Augmented Generation (RAG) for the knowledge corpus, and can be extended with plugins and tools.

## Run Locally

**Prerequisites:**
*   Node.js (v18 or higher)
*   Python 3.10 or higher
*   A Gemini API Key

The project consists of three main parts that need to be run in separate terminals.

### 1. Run the Backend Server

The backend server powers the Bond Intelligence dashboard and other services.

```bash
# Navigate to the backend directory
cd AI/backend

# Install dependencies
npm install

# Start the backend server (runs on http://localhost:3002)
npm start
```

### 2. Run the Python Agent (f13)

The Python agent provides the core AI functionalities.

```bash
# Navigate to the f13 agent directory
cd AI/f13

# It is recommended to use a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install python-dotenv rich flask google-generativeai

# Create a .env file and add your Gemini API key
echo "GEMINI_API_KEY=YOUR_API_KEY" > .env

# Run the development server (runs on http://localhost:5000)
./scripts/run_dev.sh
```

### 3. Run the Frontend Application

The frontend is the main user interface.

```bash
# In a new terminal, from the project root directory (AI/)
cd AI

# Install dependencies
npm install

# Set your Gemini API Key
# Create a .env file and add your Gemini API key
echo "VITE_GEMINI_API_KEY=YOUR_API_KEY" > .env

# Run the frontend application (runs on http://localhost:3000)
npm run dev
```

Once all three servers are running, you can access the application at `http://localhost:3000`.
