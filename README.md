# Tu Caserito Voice Assistant - Backend

This FastAPI backend handles the secure token generation and tool execution simulation for the Tu Caserito Realtime Voice Assistant.

## Features & Capabilities
*   **Session Management:** Provides a `/session` endpoint that securely generates OpenAI Ephemeral Tokens.
*   **Modular Tools Engine:** Configured with an expandable routing system (`/api/tools/*`) to handle side-effects and database operations requested by the Realtime API.
*   **Sales Simulation:** Currently includes `registrar_venta` which simulates inserting a sales record into a database.

## Architectural Decisions & Cost Optimization
1.  **Ephemeral Tokens for Security:** Instead of establishing a WebSocket connection from the frontend to the backend, and then a second WebSocket from the backend to OpenAI (which doubles latency and bandwidth costs), the backend generates Ephemeral Tokens. This keeps the `OPENAI_API_KEY` secure while allowing the browser to connect directly to OpenAI.
2.  **Tool Proxies:** The backend handles tool executions. This ensures that any interaction with databases, inventory systems, or third-party APIs remains secure and authenticated within the backend infrastructure, outside the reach of the client browser.
3.  **FastAPI for Concurrency:** Features like asynchronous routes (`async def`) make FastAPI perfect for serving multiple client token requests concurrently with high performance.

## Architecture Diagram

```mermaid
graph TD
    A[Next.js Frontend] -->|1. Request Token| B(FastAPI /session)
    B -->|2. Generate Token via API Key| C{OpenAI API}
    C -->|3. Return Ephemeral Token| B
    B -->|4. Send Token to Client| A
    
    A <-->|5. WebRTC Audio & Data Channel| C
    
    C -->|6. Trigger Tool Call| A
    A -->|7. Proxy Tool Execution| D(FastAPI /api/tools)
    D -->|8. Simulate DB Insert| E[(Fictitious DB)]
    D -->|9. Return Result| A
```

## Running the Application
Make sure you are in the `SpeechToSpeech_Assistant` directory, have the `.venv` activated, and `.env` configured with your `OPENAI_API_KEY`.

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```
