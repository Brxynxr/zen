# Visual & Interactive Prototyping Guide (Antigravity-Native)

Decide per-question whether a visual artifact helps more than plain text:

## 1. Interactive UI Prototypes & Walkthroughs -> `generative_ui`
When comparing layouts, building interactive state machines, calculators, or UI wireframes:
- Load the built-in **`generative_ui`** skill and render a rich interactive HTML/CSS/JS widget directly inline in the chat.
- No external local server or `scripts/start-server.sh` is required.

## 2. Architecture, Flows & Data Models -> Mermaid in Artifacts
When showing system components, sequence flows, ERDs, or state transitions:
- Use **Mermaid** diagrams (`flowchart TD`, `sequenceDiagram`, `erDiagram`, `stateDiagram-v2`) inside your plan Artifact or response.
- Always quote labels containing parentheses or brackets: `nodeA["Service (Auth)"]`.

## 3. Conceptual Choices & Trade-offs -> `ask_question`
When the decision is conceptual (auth method, database engine, scope, Lean vs Scalable path):
- Use `ask_question` with concrete choices instead of visual mockups or long prose.
