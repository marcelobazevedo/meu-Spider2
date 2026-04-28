from typing import Any, Dict, Literal
from langgraph.graph import StateGraph, END
from .state import SpiderState
from .nodes import (
    explorer_node,
    schema_linker_node,
    planner_node,
    sql_generator_node,
    executor_repair_node,
    reflection_node,
    persistence_node,
)


def executor_router(state: SpiderState) -> Literal["reflection", "explorer"]:
    """
    Após execução/reparo:
    - validated=True -> reflection
    - validated=False -> explorer (nova tentativa com retry_hint)
    - fatal_error -> reflection (encerra com diagnóstico)
    """
    if state.get("validated") or state.get("fatal_error"):
        return "reflection"
    return "explorer"


def create_spider_graph(config: Dict[str, Any], model_client: Any):
    """
    Pipeline robusto:
      explorer -> schema_linker -> planner -> sql_generator -> executor_repair
                                              | success/fatal -> reflection -> persistence -> END
                                              | retry         -> explorer
    """
    workflow = StateGraph(SpiderState)

    workflow.add_node("explorer", lambda state: explorer_node(state, config))
    workflow.add_node("schema_linker", lambda state: schema_linker_node(state, config))
    workflow.add_node("planner", lambda state: planner_node(state, model_client))
    workflow.add_node("sql_generator", lambda state: sql_generator_node(state, model_client, config))
    workflow.add_node("executor_repair", lambda state: executor_repair_node(state, config, model_client))
    workflow.add_node("reflection", lambda state: reflection_node(state, model_client))
    workflow.add_node("persistence", lambda state: persistence_node(state, config))

    workflow.set_entry_point("explorer")
    workflow.add_edge("explorer", "schema_linker")
    workflow.add_edge("schema_linker", "planner")
    workflow.add_edge("planner", "sql_generator")
    workflow.add_edge("sql_generator", "executor_repair")
    workflow.add_conditional_edges(
        "executor_repair",
        executor_router,
        {
            "reflection": "reflection",
            "explorer": "explorer",
        },
    )
    workflow.add_edge("reflection", "persistence")
    workflow.add_edge("persistence", END)
    return workflow.compile()
