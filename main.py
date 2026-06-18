import json

import markdown
from app.graph import graph
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

templates = Jinja2Templates(directory="templates")


app.mount("/static", StaticFiles(directory="static"), name="static")


def build_initial_state(query, routing_mode):
    return {
        "query": query,
        "routing_mode": routing_mode,
        "selected_agent": "",
        "docs": "",
        "answer": "",
        "model_used": "",
    }


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"request": request},
    )


@app.post("/", response_class=HTMLResponse)
def ask(
    request: Request,
    query: str = Form(...),
    routing_mode: str = Form("auto"),
):
    state = build_initial_state(query, routing_mode)
    result = graph.invoke(state)

    answer_html = markdown.markdown(
        result["answer"],
        extensions=["fenced_code", "tables"],
    )

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "request": request,
            "query": query,
            "answer_html": answer_html,
            "routing_mode": routing_mode,
        },
    )


@app.get("/stream")
def stream_answer(
    query: str,
    routing_mode: str = "auto",
):
    def event_stream():
        state = build_initial_state(query, routing_mode)

        # Stream tokens only from agent nodes
        agent_nodes = {"learn", "codegen", "analyze"}

        for chunk, metadata in graph.stream(state, stream_mode="messages"):
            if metadata.get("langgraph_node") not in agent_nodes:
                continue
            token = chunk.content
            if token:
                yield f"data: {json.dumps(token)}\n\n"

        yield "data: [DONE]\n\n"

    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
        },
    )
