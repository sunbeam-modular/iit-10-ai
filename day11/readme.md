
### RAG pipeline
* User question -> Retrieval (from vector db) -> Augmentation (prompt assembly = retrieved context + user question + instructions) -> Generation (by LLM)
* Programmer has full control.
* Usullay each step is executed only once.
* Initial setup: Build knowledge base (documents -> embeddings -> vector db)

### Simple Agentic RAG
* Initial setup: Build knowledge base (documents -> embeddings -> vector db)
* User question -> Agent -> Generate Answer
* Agent = LLM + Retrieval Tool(s)
* Retrieval Tool will be called by the Agent zero or more times -- as per its reasoning.
* Decision of tool calling heavily depends on
    - Agent prompt.
    - Tool description.

### Agentic AI
* Agent = LLM + Tools
* Typical Agentic AI applications have multiple autonomous agents. Each agent is specialist in doing certain task using LLM + relevant tools.
* Example: Social Media Post Generation
    1. Research - trending topic
        - Researcher Agent -- find trending topic -- Tools: get news, get tweets, etc.
    2. Prepare the content - for that topic
        - Writer Agent -- write the post based on researched data
    3. Refine for particular social media
        - Polisher Agent -- review and refine the post
    4. Review the post
        - Reviewer Agent -- final review -- if required using Human In Loop.
    5. Schedule/post on schedule media
        - Schduler Agent -- schedule the post
* Typically this needs Agent orchestration framework. Example: langgraph, crewai, ...

### Agentic RAG
* Prerequisite: Agentic AI + RAG pipeline
* Multiple agents are responsible to produce final answer to the user question.
* Example 1 (Basic):
    * Question -> Retriever Agent -> Writer Agent -> Answer
* Example 2 (Question):
    * Question -> Planner Agent (Rewrite query) -> Retriever Agent -> Writer Agent -> Critic Agent -> Refiner Agent -> Answer

### Langgraph
* Prerequisite: Langchain, LLM, Graph DS, Python OOP + Pydantic