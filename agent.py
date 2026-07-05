from typing import TypedDict
from langgraph.graph import StateGraph, END
import random
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt


class AgentState(TypedDict):
    user_query: str
    processed_data_via_direct_instantiation: str
    processed_data_via_update_state: str
    processed_data_via_resume: str
    status: str


async def input_processing_node(state: AgentState):
    input_text = state["user_query"]
    transformed_data = f"{input_text.upper()} hey there this is from direct modification. "  # this transformation is needed for just identification purpose only.

    return {
        "processed_data_via_direct_instantiation": transformed_data,
        "status": "completed",
    }


async def via_resume(state: AgentState):
    """Updating a state variable using inline interrupt function."""
    """Interrupt inline function."""
    via_resume = interrupt(
        "Hey user! Type anything to continue processing:"
    )  # proof of interrupt inline worked is via_resume

    return {
        "processed_data_via_resume": via_resume,
        "status": " (:<- proof of interrupt inline worked is via_resume ->:) ",
    }


async def via_update_state(state: AgentState):
    # Read the data that was injected during the resume step!
    """already Updated a state variable from the main.py file using *update_state* function."""
    current_data = state.get("processed_data_via_update_state", "")
    #   current_data = user_typed
    return {
        "processed_data_via_update_state": current_data,  # proof of update_state worked from main.py file
        "status": " (:<- proof of interrupt inline worked is via resume and then update_state ->:)  "
        "**COMPLETED** ",
    }


workflow = StateGraph(AgentState)
workflow.add_node("via_update_state", via_update_state)
workflow.add_node("via_resume", via_resume)


def entry_handler(state: AgentState):
    if random.random() > 0.5:
        return "input_processer"
    else:
        return "via_resume"


workflow.add_node("input_processer", input_processing_node)
workflow.set_conditional_entry_point(
    entry_handler,
    {"input_processer": "input_processer", "via_resume": "via_resume"},
)

workflow.add_edge("via_resume", "via_update_state")
workflow.add_edge("via_update_state", END)
workflow.add_edge("input_processer", END)

memory_checkpointer = MemorySaver()

compiled_graph = workflow.compile(checkpointer=memory_checkpointer)
