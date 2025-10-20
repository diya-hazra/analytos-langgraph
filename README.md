🧠 **LangGraph Prospect Workflow**

This project demonstrates an **AI-powered prospecting workflow** using **LangGraph**, combining multiple modular agents to perform lead generation, scoring, and enrichment — all orchestrated via JSON-based workflows.

🚀 **Features**
- **Dynamic Workflow Execution** — Uses `workflow.json` to orchestrate agents dynamically.
- **Modular Agent Design** — Each agent (search, scoring, outreach, etc.) can be extended or replaced independently.
- **Customizable Configurations** — Adjust scoring weights, ICP, and filters easily.
- **Logging & Reproducibility** — Each run produces detailed logs in `/logs`.

🧩 **Project Structure**

langgraph-prospect-workflow/
│
├── agents/ # Individual agent modules
│ ├── agent_base.py
│ ├── prospect_search.py
│ ├── scoring.py
│ ├── outreach_content.py
│ ├── outreach_executor.py
│ ├── response_tracking.py
│ ├── data_enrichment.py
│ └── feedback_trainer.py
│
├── examples/ # Example workflows
│ └── workflow.example.json
│
├── logs/ # Execution logs
│ └── run_*.json
│
├── tests/ # Test scripts
│ └── test_workflow.py
│
├── langgraph_builder.py # Main workflow runner
├── workflow.json # The active workflow definition
├── requirements.txt # Dependencies
└── README.md # Project documentation

**Create & Activate Virtual Environment**
python -m venv venv
venv\Scripts\activate

**Install Dependencies**
pip install -r requirements.txt

**Run the Workflow**
python langgraph_builder.py
