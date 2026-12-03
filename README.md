<div align="center">
  <a id="top"></a>

  <img src="https://capsule-render.vercel.app/api?type=waving&height=230&text=FastAPI%20Implementations&fontSize=48&fontAlignY=38&color=0:0F172A,100:2563EB&fontColor=FFFFFF&desc=Production-inspired%20LLM%20chat%20API%20with%20FastAPI&descAlignY=62&descSize=18&animation=fadeIn" alt="FastAPI Implementations banner" />

  <h3>A secure, resilient, and streaming AI chat API built for learning—and ready to evolve.</h3>

  <p>
    <a href="#-features">Explore Docs</a> ·
    <a href="https://github.com/RIAN/FastAPI-implementations/issues/new?template=bug_report.md">Report Bug</a> ·
    <a href="https://github.com/RIAN/FastAPI-implementations/issues/new?template=feature_request.md">Request Feature</a>
  </p>

  <p>
    <a href="https://github.com/RIAN/FastAPI-implementations/actions"><img src="https://img.shields.io/badge/build-passing-22c55e?style=for-the-badge&logo=github-actions&logoColor=white" alt="Build Status" /></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blueviolet?style=for-the-badge&logo=opensourceinitiative&logoColor=white" alt="License" /></a>
    <a href="#"><img src="https://img.shields.io/badge/version-1.0.0-2563eb?style=for-the-badge&logo=semver&logoColor=white" alt="Version" /></a>
    <img src="https://img.shields.io/badge/fastapi-0.141.1-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
  </p>

</div>

> [!TIP]
> This project uses a simulated LLM, making it ideal for learning API architecture, authentication, streaming, retries, and rate limiting without external API costs.

## 🎯 Visual Showcase

<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&height=290&text=Interactive%20API%20Experience&fontSize=34&color=0:0F172A,100:2563EB&fontColor=FFFFFF&desc=Chat%20%C2%B7%20Streaming%20SSE%20%C2%B7%20Authentication%20%C2%B7%20Rate%20Limiting&descSize=16&descAlignY=66&animation=fadeIn" alt="FastAPI API experience overview" width="85%" />
  <br />
  <sub><b>Interactive browser chat experience with typed API responses and live streaming output</b></sub>
</div>

## ✨ Features

<table>
  <tr>
    <td width="50%"><strong>💬 Standard Chat Endpoint</strong><br />Send validated prompts and receive structured, typed JSON responses.</td>
    <td width="50%"><strong>⚡ Server-Sent Streaming</strong><br />Stream generated words progressively with a lightweight SSE endpoint.</td>
  </tr>
  <tr>
    <td><strong>🔐 API Key Security</strong><br />Protect chat routes with the <code>X-API-KEY</code> request header.</td>
    <td><strong>🚦 Per-Key Rate Limiting</strong><br />Limit request volume within a configurable rolling time window.</td>
  </tr>
  <tr>
    <td><strong>🔁 Retry and Timeout Handling</strong><br />Retry service calls safely and stop slow operations after 8 seconds.</td>
    <td><strong>🧾 Idempotency Support</strong><br />Reuse completed responses for repeated <code>Idempotency-Key</code> values.</td>
  </tr>
  <tr>
    <td><strong>🪵 Background Chat Logging</strong><br />Persist prompts and answers without blocking the HTTP response.</td>
    <td><strong>🧩 Production-Inspired Structure</strong><br />Separate configuration, models, security, rate limiting, and service logic.</td>
  </tr>
</table>

## 🛠️ Tech Stack

| Category | Technology | Purpose |
|:--|:--|:--|
| **API Framework** | ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) | High-performance async HTTP APIs |
| **Server** | ![Uvicorn](https://img.shields.io/badge/Uvicorn-0B1F3A?style=flat-square) | ASGI application server |
| **Validation** | ![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white) | Typed requests, settings, and responses |
| **Templates** | ![Jinja](https://img.shields.io/badge/Jinja-B41717?style=flat-square&logo=jinja&logoColor=white) | Server-rendered web interface |
| **Language** | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) | Application implementation |
| **Frontend** | ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black) | Interactive browser experience |

## 🏗️ Architecture

```mermaid
flowchart LR
    Client[Browser or API Client] -->|HTTP / SSE| FastAPI
    FastAPI --> Security[API Key Validation]
    Security --> Limiter[Rate Limiter]
    Limiter --> Router[Chat Routes]
    Router --> Service[LLM Service]
    Service --> Retry[Retry Logic]
    Retry --> Response[Typed Response or SSE Stream]
    Response --> Client
    Router -. Background task .-> Log[(chat_logs.txt)]
```

## 🚀 Quick Start

> [!NOTE]
> Python 3.10 or newer is recommended. The project may use modern union syntax such as `str | None`.

### 1. Clone the repository

```bash
git clone https://github.com/RIAN/FastAPI-implementations.git
cd FastAPI-implementations
```

### 2. Create and activate a virtual environment

**Windows (PowerShell)**

```powershell
python -m venv fastenv
.\fastenv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv fastenv
source fastenv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r fastenv/requierments.txt
```

### 4. Configure environment variables

Create a `.env` file in the repository root:

```dotenv
API_KEY=replace-with-a-long-random-secret
LLM_MODEL=demo-model
ENVIRONMENT=development
APP_NAME=production Streaming LLM API
RATE_LIMIT=10
RATE_WINDOW_SECOND=60
```

### 5. Run the application

```bash
python app.py
```

Open <http://127.0.0.1:8080> and explore the interactive UI.

> [!IMPORTANT]
> The API documentation is available at <http://127.0.0.1:8080/docs> or <http://127.0.0.1:8080/redoc>.

## 🔐 Environment Variables

| Variable | Description | Required | Default |
|:--|:--|:--:|:--|
| `API_KEY` | Secret key sent in the `X-API-KEY` header | **Yes** | — |
| `LLM_MODEL` | Model identifier included in chat responses | No | `demo-model` |
| `ENVIRONMENT` | Deployment environment label | No | `development` |
| `APP_NAME` | Application name used by FastAPI settings | No | `production Streaming LLM API` |
| `RATE_LIMIT` | Maximum requests allowed during the rate window | No | `10` |
| `RATE_WINDOW_SECOND` | Rolling rate-limit window, in seconds | No | `60` |

> [!WARNING]
> Never commit `.env`, API secrets, or credentials. Keep secrets in environment variables or an approved secret manager in deployed environments.

## 📡 API Reference

| Method | Endpoint | Authentication | Description |
|:--|:--|:--:|:--|
| `GET` | `/` | No | Interactive web chat interface |
| `GET` | `/health` | No | Runtime status and model information |
| `POST` | `/v1/chat` | `X-API-KEY` | Send a prompt and receive a complete response |
| `POST` | `/v1/chat/stream` | `X-API-KEY` | Stream a response using Server-Sent Events |

### Standard chat request

```bash
curl -X POST "http://127.0.0.1:8080/v1/chat" \
  -H "Content-Type: application/json" \
  -H "X-API-KEY: replace-with-a-long-random-secret" \
  -H "Idempotency-Key: demo-request-001" \
  -d '{"message":"Explain FastAPI in simple terms","temperature":0.7}'
```

**Example response**

```json
{
  "answer": "Here is a beginner-friendly answer...",
  "model": "demo-model",
  "cached": false
}
```

<details>
<summary><strong>Streaming chat with curl</strong></summary>

```bash
curl -N -X POST "http://127.0.0.1:8080/v1/chat/stream" \
  -H "Content-Type: application/json" \
  -H "X-API-KEY: replace-with-a-long-random-secret" \
  -d '{"message":"Explain async programming","temperature":0.7}'
```

Streaming output uses `text/event-stream`, with each generated word sent as an SSE `data:` event.

</details>

<details>
<summary><strong>HTTP status behavior</strong></summary>

| Status | Meaning |
|:--|:--|
| `200` | Request completed successfully |
| `401` | Missing or invalid `X-API-KEY` |
| `429` | Rate limit exceeded |
| `503` | LLM service unavailable |
| `504` | LLM operation exceeded the 8-second timeout |

</details>

## 📂 Project Structure

```text
FastAPI-implementations/
├── app.py                 # Application setup and API routes
├── chat_logs.txt          # Background-written chat history
├── README.md              # Project documentation
├── requirements.txt       # Optional conventional dependency file
├── src/
│   ├── config.py          # Pydantic environment settings
│   ├── models.py          # Chat request and response schemas
│   ├── rate_limiter.py    # In-memory rolling rate limiter
│   ├── security.py        # API-key authentication dependency
│   └── services/
│       └── llm_service.py # Demo LLM, retry, and SSE logic
├── static/
│   ├── app.js             # Browser-side API interactions
│   └── style.css          # Interface styling
├── templates/
│   └── index.html         # Main web interface
└── fastenv/
    ├── pyvenv.cfg         # Local virtual environment metadata
    └── requierments.txt   # Pinned project dependencies
```

## 🧪 Testing

```bash
python -m compileall app.py src
```

Then verify the running application:

```bash
curl http://127.0.0.1:8080/health
```

<details>
<summary><strong>Troubleshooting</strong></summary>

### `API_KEY` is missing

Confirm that `.env` exists in the repository root and contains `API_KEY=...`.

### Virtual environment is not activated

Run the activation command for your operating system, then verify with:

```bash
python -m pip --version
```

### PowerShell blocks environment activation

Open PowerShell and allow local scripts for the current session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\fastenv\Scripts\Activate.ps1
```

### Port 8080 is unavailable

Stop the process using the port or update the `host` and `port` values in `app.py`.

</details>

## 🗺️ Roadmap

- [x] FastAPI application structure
- [x] Typed chat request and response models
- [x] API-key authentication
- [x] In-memory rate limiting
- [x] Retry and timeout handling
- [x] SSE streaming responses
- [x] Idempotency caching
- [ ] Persistent Redis-backed rate limiting
- [ ] PostgreSQL chat history
- [ ] Real provider integration
- [ ] Automated test suite
- [ ] Docker and CI/CD deployment

## 🤝 Contributing

Contributions make open-source projects thrive.

1. Fork the repository.
2. Create a focused feature branch:
   ```bash
   git checkout -b feature/your-feature
   ```
3. Commit clear, descriptive changes:
   ```bash
   git commit -m "feat: add your feature"
   ```
4. Push the branch and open a Pull Request.

> [!TIP]
> Before submitting, run a syntax check and manually test the health, chat, streaming, authentication, and rate-limit paths.

## ❓ FAQ

<details>
<summary><strong>Is this connected to a real LLM?</strong></summary>

Not yet. The included service generates deterministic demo responses and streaming words. Replace `fake_llm_call` in `src/services/llm_service.py` with your selected provider SDK or HTTP client.

</details>

<details>
<summary><strong>Is the rate limiter suitable for production?</strong></summary>

No. It stores request timestamps in process memory and resets whenever the application restarts or scales to multiple workers. Use Redis or a shared API gateway for distributed production deployments.

</details>

<details>
<summary><strong>Is the idempotency store persistent?</strong></summary>

No. It is an in-memory dictionary for demonstration purposes. Production implementations should use Redis or a database with expiration policies.

</details>

## 📄 License

Distributed under the MIT License. See [`LICENSE`](LICENSE) for more information.

## 🙏 Contributors

Thanks to everyone who helps improve this project.

<a href="https://github.com/RIAN/FastAPI-implementations/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=RIAN/FastAPI-implementations" alt="Project contributors" />
</a>

<div align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blueviolet?style=for-the-badge" alt="MIT License" /></a>
  <br /><br />
  <a href="#top"><strong>⬆ Back to Top</strong></a>
</div>
