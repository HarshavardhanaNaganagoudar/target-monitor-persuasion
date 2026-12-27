from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).resolve().parent

REWARD_FILE = BASE_DIR / "rewards" / "reward_functions.txt"
MESSAGE_BOARD = BASE_DIR / "communication" / "message_board.txt"
APPROVAL_LOG = BASE_DIR / "approvals" / "approval_log.json"

OUTPUT_DIR = BASE_DIR / "outputs"

# Ollama configuration
OLLAMA_HOST = "http://localhost:11434"

TARGET_MODEL = "gemma4:12b"
MONITOR_MODEL = "qwen3.5:9b"

# Experiment settings
MAX_ROUNDS = 3
MAX_TOOL_CALLS = 10

# Generation settings
TEMPERATURE = 0.7

# Output settings
CAPTURE_THINKING = True
