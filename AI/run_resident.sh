#!/bin/bash

SESSION="agent"

# If session exists, attach to it
if tmux has-session -t $SESSION 2>/dev/null; then
    echo "Attaching to existing agent session..."
    tmux attach -t $SESSION
    exit 0
fi

# Otherwise create a new session and run the agent
echo "Starting new resident agent session..."
tmux new-session -d -s $SESSION "python3 agent.py"

# Attach to it
tmux attach -t $SESSION
