from fastapi import FastAPI, HTTPException
import uvicorn
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field
from agent import compiled_graph
from langgraph.types import Command

app = FastAPI(title="Data transfering learining between agent and fastapi.")


class UserInputQuery(BaseModel):
    thread_id: str
    user_query: str = Field(description="The input query string for the agent")


@app.get("/")
async def root():
    return {
        "message": "Welcome to the data transfering learning between agent and fastapi."
    }


@app.post("/agent/insert_text")
async def query_transfer(payload: UserInputQuery):
    try:
        initial_state = {
            "user_query": payload.user_query,
            "processed_data_via_direct_instantiation": None,
            "processed_data_via_update_state": None,
            "processed_data_via_resume": None,
            "status": "started",
        }

        thread_id = payload.thread_id
        config = {"configurable": {"thread_id": thread_id}}
        final_state = await compiled_graph.ainvoke(initial_state, config=config)
        graph_snapshot = compiled_graph.get_state(config)

        return {
            "message": "Resumed and finished!",
            "final_state_values": final_state,
            "next_node_remaining": list(graph_snapshot.next),
            "current_state_snapshot": graph_snapshot.values,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Agent runtime error: {str(e)}")


# NEW ROUTE: To test resuming the interrupted state via Bash
@app.post("/agent/resume")
async def resume_agent(payload: UserInputQuery):
    try:
        config = {"configurable": {"thread_id": payload.thread_id}}

        compiled_graph.update_state(
            config,
            {
                "processed_data_via_update_state": "hey there this is from update_state ... :)."
            },
        )

        # Send a blank resume command to tell it to continue executing
        final_state = await compiled_graph.ainvoke(
            Command(resume="hey there this is from resume ... :)"), config=config
        )

        graph_snapshot = compiled_graph.get_state(config)
        return {
            "message": "Resumed and finished!",
            "final_state_values": final_state,
            "next_node_remaining": list(graph_snapshot.next),
            "current_state_snapshot": graph_snapshot.values,
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Resume error: {str(e)}")


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
