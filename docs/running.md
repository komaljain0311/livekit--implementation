
# Running the Project

Ensure both your Python backend (AI Agent) and Next.js frontend are running simultaneously for the full experience.

## 1. Start Next.js Frontend Development Server

Navigate to your Next.js frontend directory (e.g., `frontend/`).

* **Command:**

    ```bash
    npm run dev
    # or
    yarn dev
    ```

    *This command starts the Next.js development server, which serves both your frontend application and its API routes. It is typically accessible at `http://localhost:3000`.*

## 2. Start Python Backend AI Agent

In a **separate terminal**, navigate to your Python backend directory (e.g., `backend/`).

* **Activate Virtual Environment (if not already active):**

    ```bash
    source venv/bin/activate
    ```

* **Command:**

    ```bash
    python agents.py start
    ```

    *This command starts your LiveKit AI agent, which includes the AI logic and tools (like `get_weather` and `get_news` if implemented).*

## Accessing the Application

Once both are running, you can open your browser to the Next.js frontend URL:
`http://localhost:3000`

You should see the "Cogent Infotech Voice Assistant" UI. Click "Connect to Voice Assistant" to establish a connection to the LiveKit room and begin interacting with your multilingual AI voice assistant.

</markdown>