### Pydantic
* Pydantic is data validation and config/settings management library.
* Type-hinting is only useful for IDEs. However it is ignored by runtime (PVM).
* Pydantic enforces the type-hints at runtime. It can also apply constraints on data fields at runtime.
* Pydantic library is written in Rust -- Efficient execution.
* Pydantic library used in many frameworks:
    - FastAPI - to produce API documentation and validation.
    - Langchain - to produce structured output from LLM.
    - Langgraph - to maintain agent graph state.
* Installation:
    > pip install pydantic

