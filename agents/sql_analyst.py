import os
import sys

sys.stdout.reconfigure(encoding="utf-8")

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from utils.llm_pick import pick_llm
from models.schema import AgentSchema

### AI AGENT NODE ###
