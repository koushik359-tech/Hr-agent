"""Agent interaction endpoints — chat with the HR onboarding agent."""

import logging

from fastapi import APIRouter, Depends, HTTPException
from langchain_core.messages import HumanMessage
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.onboarding import AgentChatRequest, AgentChatResponse, OnboardingRead
from app.services import onboarding_service
from app.agent.graph import onboarding_agent

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/agent", tags=["agent"])


@router.post("/chat", response_model=AgentChatResponse)
async def chat_with_agent(req: AgentChatRequest, db: Session = Depends(get_db)):
    """Send a message to the onboarding agent and get a response."""
    try:
        initial_state = {
            "messages": [HumanMessage(content=req.message)],
            "employee_id": req.employee_id,
            "onboarding_id": None,
            "current_task_id": None,
            "actions_taken": [],
            "is_complete": False,
        }

        result = await onboarding_agent.ainvoke(initial_state)

        ai_messages = [
            m for m in result["messages"]
            if hasattr(m, "content") and m.type == "ai" and m.content
        ]
        reply = ai_messages[-1].content if ai_messages else "Onboarding actions completed."

        tool_messages = [m for m in result["messages"] if m.type == "tool"]
        actions = [f"Executed: {m.name}" for m in tool_messages]

        onboarding_status = None
        if req.employee_id:
            ob = onboarding_service.get_onboarding(db, req.employee_id)
            if ob:
                onboarding_status = OnboardingRead.model_validate(ob)

        return AgentChatResponse(
            reply=reply,
            actions_taken=actions,
            onboarding_status=onboarding_status,
        )
    except Exception as e:
        logger.exception("Agent chat failed")
        raise HTTPException(status_code=500, detail=f"Agent error: {str(e)}")


@router.post("/onboard/{employee_id}", response_model=AgentChatResponse)
async def onboard_employee(employee_id: int, db: Session = Depends(get_db)):
    """Onboard an employee — just pass the employee ID."""
    message = (
        f"Fully onboard employee with ID {employee_id}. "
        f"Fetch their details, initialize onboarding, then run all tasks in order and mark each complete."
    )
    req = AgentChatRequest(message=message, employee_id=employee_id)
    return await chat_with_agent(req, db)
