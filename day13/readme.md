
### LangGraph State Updatation
* **Default behaviour**: The state returned by a node simply overwrites the global state.
    ```python
    def my_node(state: ChatState):
        return {"count": state.count + 1}
    ```
    * The count in global state is overwritten -- old count + 1.
* **Reducer Function**: Instead of overriding, the state returned by the node can be combined/merged into global state. This can be done by specifying reducer function/operator.
    ```python
    def my_node(state: ChatState):
        return {"messages": ["Hello..."]}
    ```
    * The list returned from my_node() should be added/appended to global state messages.
        * Logically: newstate messages = oldstate messages list + list returned from node
        * We can use `operator.add`

### Python Annotated
* Annotated associate some metadata with the type without modifying the type.
    ```python
    age: int = 42
    ```
    ```python
    age: Annotated[int, "age of person"] = 42
    ```
* In our demo -- demo58_v2.py
    ```python
    messages: Annotated[list[str], operator.add] = []
    ```
    * messages is `list[str]`
    * `operator.add` is reducer fn associated with the type.
    * Whenever another list is written to the state, it will "add" it (instead of replace/overwrite).
