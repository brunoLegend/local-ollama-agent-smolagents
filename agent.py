from smolagents import CodeAgent, FinalAnswerTool, LiteLLMModel
import yaml

import tools
from Gradio_UI import GradioUI


final_answer_tool = FinalAnswerTool()
model = LiteLLMModel(
    model_id="ollama_chat/qwen2:7b",
    api_base="http://127.0.0.1:11434",
    num_ctx=8192,
)

with open("prompts.yaml", "r") as stream:
    prompts = yaml.safe_load(stream)


# We're creating our CodeAgent
agent = CodeAgent(
    model=model,
    tools=[final_answer_tool, tools.get_characters_in_common, tools.get_current_time_in_timezone],  # add your tools here (don't remove final_answer)
    max_steps=6,
    verbosity_level=1,
    planning_interval=None,
    name=None,
    description=None,

)

GradioUI(agent).launch()
