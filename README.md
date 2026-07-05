# langgraph-fastapi-bridge
# Learning LangGraph & FastAPI Integration

This project is a hands-on experiment built to learn how **FastAPI (a backend web framework)** and **LangGraph (a stateful AI agent graph workflow)** pass data back and forth, manage memory states, and interact with a user.

---

## 🧭 Concept: How Do FastAPI Ports Work Here?

When you run `python main.py`, your server starts listening on `http://127.0.0.1:8000`. 
Think of `127.0.0.1` (localhost) as the **street address** of your computer, and port `8000` as a **specific door** to that address.

* **What is the port for?** It allows a frontend User Interface (UI), a mobile app, or a tool like `curl` to talk directly to your Python code.
* **The Flow:** 
  1. A user types something into a UI.
  2. The UI sends a web request through **Port 8000**.
  3. **FastAPI** intercepts it at Port 8000, packages the text into a dictionary (`AgentState`), and hands it to **LangGraph**.
  4. **LangGraph** processes the logic and returns the updated state to FastAPI.
  5. FastAPI sends the answer back out through **Port 8000** to the UI.

---

## 🧠 The 3 Ways This Project Modifies Agent State

This codebase explicitly tests the three core patterns of handling state data in LangGraph:

1. **Direct Instantiation (`ainvoke`)**: Passing initial text (`user_query`) right into the graph when it starts.
2. **State Interruption (`interrupt`)**: Halting the agent mid-execution inside the `via_resume` node to wait for human feedback.
3. **External Mutation (`update_state`)**: Forcing a backend change to a specific state variable (`processed_data_via_update_state`) from the FastAPI `/agent/resume` route before letting the agent finish.

---

## 🚀 How to Run and Test

### 1. Install Dependencies
Make sure you have the required packages installed:
```bash
pip install fastapi uvicorn langgraph pydantic
```

### 2. Start the Server
Run the application from your terminal:
```bash
python main.py
```
Your terminal will show that Uvicorn is running on `http://127.0.0.1:8000`.

### 3. Open the Interactive Swagger UI
Open your web browser and navigate to:
```url
http://127.0.0
```
FastAPI automatically builds a visual webpage here. You can click on the routes, type in a custom `thread_id` and `user_query`, and hit **Execute** to watch the data pass through your graph nodes in real-time!
