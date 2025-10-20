import json
import importlib
import re
from pathlib import Path
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()  # loads .env if present

def load_workflow(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def resolve_inputs(obj, context, config):
    # Recursively resolve templates like "{{prospect_search.output.leads}}"
    if isinstance(obj, str):
        matches = re.findall(r"\{\{(.+?)\}\}", obj)
        out = obj
        for m in matches:
            key = m.strip()
            if key.startswith("config."):
                val = config.get(key.split(".",1)[1])
            else:
                parts = key.split(".")
                val = context
                for p in parts:
                    if isinstance(val, dict) and p in val:
                        val = val[p]
                    else:
                        val = None
                        break
            out = out.replace("{{"+m+"}}", json.dumps(val) if val is not None else "null")
        try:
            return json.loads(out)
        except:
            return out
    if isinstance(obj, dict):
        return {k: resolve_inputs(v, context, config) for k,v in obj.items()}
    if isinstance(obj, list):
        return [resolve_inputs(v, context, config) for v in obj]
    return obj

def _camel_to_snake(name: str) -> str:
    # Convert CamelCase like "ProspectSearchAgent" -> "prospect_search_agent"
    import re
    s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
    snake = re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower()
    return snake

def dynamic_import(agent_name: str):
   
    attempts = []
    # 1) camelCase (original)
    camel = agent_name[0].lower() + agent_name[1:]
    attempts.append(camel)

    # 2) snake_case full class name
    snake_full = _camel_to_snake(agent_name)
    attempts.append(snake_full)

    # 3) lowercase combined
    attempts.append(agent_name.lower())

    # 4) if class name endswith 'Agent', try without 'Agent' as snake
    if agent_name.endswith("Agent"):
        base = agent_name[:-5]
        attempts.append(_camel_to_snake(base))
        attempts.append(base.lower())

    tried = []
    for modname in attempts:
        module_path = f"agents.{modname}"
        tried.append(module_path)
        try:
            module = importlib.import_module(module_path)
            cls = getattr(module, agent_name)
            return cls
        except ModuleNotFoundError:
            # try next
            continue
        except AttributeError:
            # module found but class not found - raise a clearer error
            raise ImportError(f"Module '{module_path}' found but no class named '{agent_name}' inside it.")
    # If we get here, none worked
    raise ModuleNotFoundError(f"Could not import agent class '{agent_name}'. Attempted modules: {tried}")


def run_workflow(workflow):
    context = {"config": workflow.get("config", {})}
    logs = []
    for step in workflow.get("steps", []):
        step_id = step.get("id")
        print(f"\n=== Running step: {step_id} ({step.get('agent')}) ===")
        resolved_inputs = resolve_inputs(step.get("inputs", {}), context, workflow.get("config", {}))
        print("Resolved inputs:", resolved_inputs)
        AgentClass = dynamic_import(step.get("agent"))
        agent = AgentClass(config=step.get("tools", {}))
        output = agent.run(resolved_inputs)
        print("Output:", output)
        context.setdefault(step_id, {})["output"] = output
        logs.append({"step": step_id, "inputs": resolved_inputs, "output": output})
    Path("logs").mkdir(exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = Path("logs")/f"run_{ts}.json"
    with open(log_file, "w", encoding="utf-8") as f:
        json.dump({"workflow": workflow.get("workflow_name"), "logs": logs}, f, indent=2)
    print(f"\nWorkflow finished. Logs written to {log_file}")
    return context

if __name__ == "__main__":
    wf_path = "examples/workflow.example.json"
    if not Path(wf_path).exists():
        print("Workflow file not found:", wf_path)
        exit(1)
    workflow = load_workflow(wf_path)
    run_workflow(workflow)
