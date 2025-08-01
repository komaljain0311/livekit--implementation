# Frontend Setup (Next.js)

This section guides you through setting up your Next.js frontend application, which provides the user interface for the LiveKit Voice Assistant.

## 1. Install Frontend Dependencies

Navigate into your Next.js frontend project directory (e.g., `frontend/`).

First, ensure all base dependencies are installed:

* **Command:**

    ```bash
    npm install
    # or
    yarn install
    ```

Then, install specific packages required for LiveKit and other utilities:

* **Command:**

    ```bash
    npm i livekit-server-sdk
    ```

    *This package is primarily used for generating LiveKit access tokens on the server-side (within your Next.js API routes).*

* **Command:**

    ```bash
    npm i uuid
    ```

    *This package is used for generating unique identifiers (UUIDs) for rooms and users.*

* **Command:**

    ```bash
    npm i @livekit/components-react
    ```

    *This package provides a component library for LiveKit, simplifying the integration of real-time audio/video functionalities into your React application.*

* **Command:**

    ```bash
    npm i @livekit/components-styles
    ```

    *This package provides the default styling for `@livekit/components-react` components. It is crucial for the UI to render correctly.*

* **Command:**

    ```bash
    npm i livekit-client
    ```

    *This package provides the core LiveKit client-side SDK, offering lower-level access to LiveKit functionalities.*

* **Command:**

    ```bash
    npm i class-variance-authority @radix-ui/react-slot
    ```

    *These packages are likely dependencies for your custom `Button` component (e.g., if you're using Shadcn UI).*

## 2. Initialize and Add Shadcn UI Components

Shadcn UI is a collection of reusable components. If your project uses it, follow these steps to integrate its components into your project's structure:

* **Command:**

    ```bash
    npx shadcn@latest init
    ```

    *This command initializes Shadcn UI in your project, setting up configuration and utility files. You can typically use the default settings during the prompts.*

* **Command:**

    ```bash
    npx shadcn@latest add button
    ```

    *This command adds the `Button` component to your project's component library, as it's utilized in the frontend design.*

## 3. Configure Environment Variables (`.env.local` file)

Locate the `.env.local` file in the root of your Next.js frontend project. If it doesn't exist, create an empty file with this name. This file is used to store environment variables that are accessible to your Next.js application.

* **Important Note:** Variables prefixed with `NEXT_PUBLIC_` are exposed to the browser (client-side), while others are only available on the server-side (e.g., in Next.js API routes).

Add or update the following environment variables in your `.env.local` file:


NEXT_PUBLIC_LK_SERVER_URL=wss://your-livekit-server.cloud # For frontend LiveKitRoom
LIVEKIT_URL=https://your-livekit-server.cloud             # For backend API route (RoomServiceClient)
LIVEKIT_API_KEY=your_livekit_api_key
LIVEKIT_API_SECRET=your_livekit_api_secret


* **`NEXT_PUBLIC_LK_SERVER_URL`**: This is the **WebSocket URL** of your LiveKit server (e.g., `wss://tmu-interns-voice-agent-0vskwpmn.livekit.cloud`). It **must** start with `wss://` (or `ws://` for local non-TLS connections) and is used by the `LiveKitRoom` component in your frontend.

* **`LIVEKIT_URL`**: This is the **HTTP/HTTPS URL** of your LiveKit server (e.g., `https://tmu-interns-voice-agent-0vskwpmn.livekit.cloud`). It is used by the `RoomServiceClient` in your Next.js API route (`route.ts`).

* **`LIVEKIT_API_KEY`**: Your LiveKit API Key, obtained from your LiveKit dashboard under Settings > API keys.

* **`LIVEKIT_API_SECRET`**: Your LiveKit API Secret, obtained from your LiveKit dashboard under Settings > API keys.

*These values should be consistent with the credentials used by your Python backend's `.env` file.*

## 4. Running the Application

Ensure both your Python backend (AI Agent) and Next.js frontend are running simultaneously for the full experience.

### 4.1. Start Next.js Frontend Development Server

Navigate to your Next.js frontend directory.

* **Command:**

    ```bash
    npm run dev
    # or
    yarn dev
    ```

    *This command starts the Next.js development server, which serves both your frontend application and its API routes. It is typically accessible at `http://localhost:3000`.*

### 4.2. Start Python Backend AI Agent

In a **separate terminal**, navigate to your Python backend directory.

* **Activate Virtual Environment (if not already active):**

    ```bash
    source venv/bin/activate
    ```

* **Command:**

    ```bash
    python agents.py start
    ```

    *This command starts your LiveKit AI agents, which includes the AI logic and tools (like `get_weather` and `get_news` if implemented).*

Once both are running, you can open your browser to the Next.js frontend URL (`http://localhost:3000`), click "Connect to Voice Assistant," and begin interacting with your multilingual AI voice assistant.
