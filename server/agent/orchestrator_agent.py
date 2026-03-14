"""Create a LangChain structured agent to orchestrate medicine purchases.

Exposes `get_orchestrator_agent()` which returns an AgentExecutor instance.
"""
from typing import Any, List
import logging

try:
    from langchain.agents import create_structured_chat_agent
    from langchain.agents import AgentExecutor
except Exception as e:
    # Provide a clearer error message about LangChain version incompatibility
    try:
        import langchain
        lc_ver = getattr(langchain, "__version__", "unknown")
    except Exception:
        lc_ver = "not installed or failed to import"
    raise ImportError(
        "Failed to import 'create_structured_chat_agent' from langchain.agents. "
        f"This usually means your installed langchain version ({lc_ver}) is incompatible with this project. "
        "Please install a compatible langchain release (e.g. `pip install -U langchain`) or pin the version used by the project. "
        "After installing, restart the server. Original error: " + str(e)
    )
from langchain.prompts import ChatPromptTemplate

from server.services.gemini_client import get_llm
from server.agent import orchestrator_tools as agent_tools
from server.agent.orchestrator_prompts import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE


def _load_tools() -> List[Any]:
    """Load and return LangChain tool callables for the agent."""
    return [
        agent_tools.search_pharmacies,
        agent_tools.choose_best_pharmacy,
        agent_tools.create_one_time_payment,
        agent_tools.create_autopay_mandate,
        agent_tools.charge_autopay_mandate,
    ]


def get_orchestrator_agent(verbose: bool = True) -> AgentExecutor:
    """Create and return the orchestrator AgentExecutor.

    The executor runs the structured chat agent with the Gemini LLM and the
    tools defined in `server.agent.orchestrator_tools`.
    """
    llm = get_llm()

    tools = _load_tools()

    system = SYSTEM_PROMPT
    user_template = USER_PROMPT_TEMPLATE
    prompt = ChatPromptTemplate.from_template(system + "\n" + user_template)

    agent = create_structured_chat_agent(llm=llm, tools=tools, system_message=system)
    executor = AgentExecutor.from_agent_and_tools(agent=agent, tools=tools, verbose=verbose)

    if verbose:
        logging.getLogger("langchain").setLevel(logging.INFO)

    return executor
