# Environment Variables

This project relies on environment variables for sensitive information and configuration.

## `.env.local` File (for Next.js Frontend/API)

Create a file named `.env.local` in the root of your Next.js project. This file is ignored by Git and is suitable for local development secrets.

### Required Variables

| Variable Name             | Description                                                                 | Example Value                                  | Scope     |
| :------------------------ | :-------------------------------------------------------------------------- | :--------------------------------------------- | :-------- |
| `LIVEKIT_API_KEY`         | Your LiveKit API Key (for backend authentication)                           | `APISomeKey`                                   | Backend   |
| `LIVEKIT_API_SECRET`      | Your LiveKit API Secret (for backend authentication)                        | `SECRETYourSecret`                             | Backend   |
| `LIVEKIT_URL`             | The HTTP/HTTPS URL of your LiveKit server (for backend `RoomServiceClient`) | `https://your-livekit-server.cloud` or `http://localhost:7880` | Backend   |
| `NEXT_PUBLIC_LK_SERVER_URL` | The WebSocket URL of your LiveKit server (for frontend `LiveKitRoom`)       | `wss://your-livekit-server.cloud` or `wss://localhost:7880` | Frontend  |

**Example `.env.local` content:**


LIVEKIT_API_KEY=APIJrKWwYBgk3t5
LIVEKIT_API_SECRET=ZEVT1NdzbIkz37uoBDnQlIoLAe7mMSYGcNIQYm8aec
LIVEKIT_URL=https://tmu-interns-voice-agent-0vskwpmn.livekit.cloud
NEXT_PUBLIC_LK_SERVER_URL=wss://tmu-interns-voice-agent-0vskwpmn.livekit.cloud


## `.env` File (for Python Backend Agent)

Create a file named `.env` in your Python backend directory. This file is used by `python-dotenv` to load configurations for the agent.

### Required Variables

| Variable Name      | Description                                                 | Example Value                                  | Scope   |
| :----------------- | :---------------------------------------------------------- | :--------------------------------------------- | :------ |
| `LIVEKIT_URL`      | Your LiveKit WebSocket URL (for agent connection)           | `wss://your-livekit-server.cloud`              | Backend |
| `LIVEKIT_API_KEY`  | Your LiveKit API Key (for agent authentication)             | `APISomeKey`                                   | Backend |
| `LIVEKIT_API_SECRET` | Your LiveKit API Secret (for agent authentication)          | `SECRETYourSecret`                             | Backend |
| `OPENAI_API_KEY`   | Your OpenAI API Key (if your agent uses OpenAI models)      | `sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`  | Backend |

**Example `.env` content for Python Agent:**


LIVEKIT_URL=wss://tmu-interns-voice-agent-0vskwpmn.livekit.cloud
LIVEKIT_API_KEY=APIJrKWwYBgk3t5
LIVEKIT_API_SECRET=ZEVT1NdzbIkz37uoBDnQlIoLAe7mMSYGcNIQYm8aec
OPENAI_API_KEY=sk-your_openai_api_key_here


**Important Security Note:** Never commit your `.env.local` or `.env` files to version control. For production deployments, configure these variables directly in your hosting environment (e.g., Vercel, Netlify, Kubernetes secrets).

</markdown>