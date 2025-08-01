# Python Backend Setup

This section outlines the steps to set up and configure your LiveKit AI Agent, which serves as the Python backend for voice assistant functionalities.

## 1. Initialize Python Backend Virtual Environment

Navigate into your Python backend directory (e.g., `backend/`).

* **Command (using `uv`, recommended):**

    ```bash
    uv venv -f python3.11 venv
    ```

    *This command creates a Python virtual environment named `venv` using Python version 3.11.*

* **Alternative Command (using Python's built-in `venv`):**

    ```bash
    python -m venv venv
    ```

## 2. Activate Python Virtual Environment

Activate the virtual environment you just created. This ensures that any packages you install are isolated to this project.

* **Command:**

    ```bash
    source venv/bin/activate
    ```

    *You'll know the virtual environment is active when `(venv)` appears in your terminal prompt.*

## 3. Install Python Dependencies

With the virtual environment activated, install the necessary Python packages using `uv` and `pyproject.toml`.

1.  **Ensure `pyproject.toml` is present:**
    Make sure you have a `pyproject.toml` file in your Python backend directory that lists your project's dependencies, including `livekit-agents` and `python-dotenv`. A minimal `pyproject.toml` might look like this:

    ```toml
    [project]
    name = "livekit-voice-agent"
    version = "0.1.0"
    dependencies = [
        "livekit-agents",
        "python-dotenv",
        # Add any other dependencies your agent needs, e.g., openai
        "openai"
    ]

    [build-system]
    requires = ["setuptools>=61.0"]
    build-backend = "setuptools.build_meta"
    ```

2.  **Install dependencies in editable mode:**

    ```bash
    uv pip install -e .
    ```

    *This command installs all dependencies listed in your `pyproject.toml` and installs your project in "editable" mode, which is convenient for development.*

## 4. Create `agents.py` File

Create a file named `agents.py` in your Python backend directory (e.g., `backend/agent.py`) and paste the boilerplate code provided in the LiveKit documentation for setting up an agent.

## 5. Configure Environment Variables (`.env` file)

Create a file named `.env` in your Python backend directory and add the following environment variables. This file is used by `python-dotenv` to load configurations.


LIVEKIT_URL=wss://your-livekit-server.cloud
LIVEKIT_API_KEY=your_livekit_api_key
LIVEKIT_API_SECRET=your_livekit_api_secret
OPENAI_API_KEY=your_openai_api_key


* **`LIVEKIT_URL`**: Your LiveKit WebSocket URL (e.g., `wss://tmu-interns-voice-agent-0vskwpmn.livekit.cloud`), found in the LiveKit dashboard under Settings > API keys.

* **`LIVEKIT_API_KEY`**: Your LiveKit API Key, found in the LiveKit dashboard under Settings > API keys.

* **`LIVEKIT_API_SECRET`**: Your LiveKit API Secret, found in the LiveKit dashboard under Settings > API keys.

* **`OPENAI_API_KEY`**: Your OpenAI API Key, obtained from your OpenAI dashboard.

*These keys are crucial for the AI agent to connect to LiveKit and use OpenAI's models (if your agent integrates with OpenAI).*

## 6. Download Model Files

If your AI voice assistant requires specific model files (e.g., for local speech recognition or processing), download them.

* **Command:**

    ```bash
    python agents.py download_files
    ```

    *This command executes a script within your `agent.py` to download necessary model files. This might take some time depending on model sizes.*

## 7. Start the LiveKit Agent

Once all dependencies are installed and environment variables are configured, you can start your LiveKit AI Agent.

* **Command:**

    ```bash
    python agents.py start
    ```
    *This command will start your Python agent, allowing it to connect to your LiveKit server and process voice interactions.*
