Here’s a polished, ready-to-commit **`SETUP.md`** file you can drop into your project root 👇

---

````markdown
# 🚀 Project Setup & Run Guide

This guide explains how to set up and run the **DataConsumer** project — including installing dependencies, starting the MQTT broker, and running both the producer and consumer services.

---

## 🧩 1. Install Dependencies

1. Navigate to the project root:
   ```bash
   cd DataConsumer
````

2. Install [`uv`](https://github.com/astral-sh/uv) — a fast Python package manager:

   ```bash
   pip install uv
   ```

3. Install all project dependencies:

   ```bash
   uv sync
   ```

This will create a virtual environment (if not already present) and install everything listed in your `pyproject.toml` or `requirements.txt`.

---

## 🔌 2. Set Up MQTT Broker

1. Install **Mosquitto** (an MQTT broker):

   ```bash
   sudo apt install mosquitto
   ```

2. Enable and start the service:

   ```bash
   sudo systemctl enable mosquitto
   sudo systemctl start mosquitto
   ```

3. (Optional) Verify Mosquitto is running:

   ```bash
   sudo systemctl status mosquitto
   ```

---

## ⚙️ 3. Running the Services

### 🛰 Start the Consumer (FastAPI app)

From the `DataConsumer` directory, run:

```bash
uv run uvicorn src.main:app --reload
```

This will:

* Start the FastAPI server
* Initialize database connections
* Launch the MQTT consumer in a separate background thread

---

### 💡 Start the Producer

In a new terminal window, from the same project directory:

```bash
uv sync
python3 main.py
```

This script will:

* Read your data file (ensure the file path is set in `main.py`)
* Publish each record to the MQTT broker
* Stream the data to the FastAPI consumer service in real-time

---

## ✅ Summary

| Component            | Command                                | Description                        |
| -------------------- | -------------------------------------- | ---------------------------------- |
| Install dependencies | `uv sync`                              | Installs all required dependencies |
| Start MQTT broker    | `sudo systemctl start mosquitto`       | Starts the MQTT message broker     |
| Run consumer         | `uv run uvicorn src.main:app --reload` | Launches FastAPI + MQTT consumer   |
| Run producer         | `python3 main.py`                      | Publishes data to MQTT broker      |

---

## 🧠 Notes

* Ensure PostgreSQL is running and configured before starting the consumer.
* For testing, you can use the Mosquitto broker running on `localhost` (default port `1883`).
* Data flow:

  ```
  Producer → MQTT Broker → Consumer (FastAPI) → PostgreSQL
  ```

---

