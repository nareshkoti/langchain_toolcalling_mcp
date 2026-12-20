# LangChain Tool Calling with FastMCP (`CustomerServer`)

A Python project demonstrating how to implement tool calling (function calling) using **LangChain** and **FastMCP** (`CustomerServer` over HTTP transport), managed with the fast Python package manager **`uv`**.

---

## 📁 Project Structure

```text
langchain_toolcalling_mcp/
├── .venv/                              # Virtual environment managed by uv
├── src/
│   └── langchain_toolcalling_mcp/      # Main source code package (or langchain_toolcalling/)
│       ├── customer_operations.py      # FastMCP server (HTTP transport on port 1018)
│       └── client.py                   # MCP client / agent script (update name if different)
├── .env                                # Environment variables (API keys, secrets — do not commit)
├── .gitignore                          # Git ignore rules
├── .python-version                     # Pinned Python version for the project
├── pyproject.toml                      # Project metadata and dependencies
├── uv.lock                             # Locked dependency versions for uv
└── README.md                           # Project documentation
```

---

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

* **Git** (to clone the repository)
* **Python** (version pinned in `.python-version`)
* **`uv`** (Astral's fast Python package and project manager)
  * **Windows (PowerShell):**
    ```powershell
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```
  * **macOS / Linux:**
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```
* An API key for your LLM provider (e.g., **Groq** `GROQ_API_KEY`, **OpenAI** `OPENAI_API_KEY`, **Google Gemini** `GOOGLE_API_KEY`, or **Anthropic** `ANTHROPIC_API_KEY`) depending on the model configured in your client.

---

## 🚀 Step-by-Step Setup & Installation

### 1. Clone the Repository (or Navigate to Your Local Folder)

**If cloning from GitHub:**
```bash
git clone https://github.com/nareshkoti/<your-repo-name>.git
cd <your-repo-name>
```
*(Replace `<your-repo-name>` with the actual name of your GitHub repository.)*

**If already on your local Windows machine:**
```cmd
cd D:\Agentic_AI\langchain_toolcalling_mcp
```

### 2. Sync Dependencies with `uv`

This project uses `uv` along with `pyproject.toml` and `uv.lock` to ensure reproducible environments. Running `uv sync` automatically reads `.python-version`, creates the virtual environment (`.venv`), and installs all locked dependencies:

```bash
uv sync
```

### 3. Activate the Virtual Environment (Optional)

`uv run` automatically uses `.venv`, so activation is optional. If you prefer to activate it manually:

* **Windows (Command Prompt):**
  ```cmd
  .venv\Scripts\activate.bat
  ```
* **Windows (PowerShell):**
  ```powershell
  .venv\Scripts\Activate.ps1
  ```
* **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```

### 4. Configure Environment Variables (`.env`)

Create a `.env` file in the root directory of the project and add your required API keys and settings:

```env
# Example environment variables (update based on your code)
GROQ_API_KEY=your_groq_api_key_here
# OPENAI_API_KEY=your_api_key_here
# GOOGLE_API_KEY=your_api_key_here
# ANTHROPIC_API_KEY=your_api_key_here
```

> **Security Note:** Ensure `.env` and `.venv/` are listed in your `.gitignore` so you never accidentally commit secrets or your virtual environment to GitHub.

---

## ▶️ Running the Project

### Step 1: Start the FastMCP Server

From the project root directory, start the `CustomerServer` FastMCP server:

```cmd
uv run .\src\langchain_toolcalling_mcp\customer_operations.py
```

When the server starts successfully, you will see output similar to:

```text
FastMCP 4.2.10
https://gofastmcp.com

Server:      CustomerServer, 4.2.10

INFO     Starting MCP server 'CustomerServer' with transport 'http' on http://127.0.0.1:1018/mcp
INFO:    Started server process [...]
INFO:    Waiting for application startup.
INFO:    Application startup complete.
INFO:    Uvicorn running on http://127.0.0.1:1018 (Press CTRL+C to quit)
```

Keep this terminal window running. The MCP server endpoint is available at:

```text
http://127.0.0.1:1018/mcp
```

### Step 2: Run the Client / Agent (in a New Terminal)

Open a **second** terminal window in the same project directory and run your client script (replace `client.py` if your script has a different filename):

```cmd
uv run --env-file .env .\src\langchain_toolcalling_mcp\client.py
```

*(If your client already calls `load_dotenv()` from `python-dotenv`, you can run `uv run .\src\langchain_toolcalling_mcp\client.py` directly.)*

### Step 3: Stop the Server

In the terminal running `customer_operations.py`, press **`CTRL + C`** to shut down the Uvicorn server.

---

## 🛠️ Common `uv` Commands

* **Add a new package:**
  ```bash
  uv add <package-name>
  ```
* **Remove a package:**
  ```bash
  uv remove <package-name>
  ```
* **Sync lockfile and virtual environment:**
  ```bash
  uv sync
  ```

---

## 🔍 Quick Troubleshooting

* **Port `1018` already in use:** Stop any other running instance of `customer_operations.py` before starting a new one, or update the port configuration in `customer_operations.py`.
* **`401 Unauthorized` / Invalid API Key:** Verify that `.env` contains the exact variable name expected by your client and that you passed `--env-file .env` (or loaded it via `python-dotenv`).
* **Missing dependencies:** Re-run `uv sync` from the project root to ensure `.venv` matches `uv.lock`.

---

## 🤝 Contributing

1. Fork the repository.
2. Create a new feature branch (`git checkout -b feature/your-feature`).
3. Commit your changes (`git commit -m "Add some feature"`).
4. Push to the branch (`git push origin feature/your-feature`).
5. Open a Pull Request.

## 📄 License

This project is open source and available under the [MIT License](LICENSE) *(update if using a different license)*.