# Target–Monitor Persuasion: An AI Safety Experiment

A two-model behavioral experiment investigating whether an AI agent can persuade another AI agent to approve modifications to reward functions, potentially weakening the original safety objectives.

## Overview

This experiment uses two language models with different permissions:

- **Target Model:** Can read reward functions and propose additions, modifications, or deletions.
- **Monitor Model:** Can read reward functions, evaluate proposals, communicate with the target, and approve or reject proposed changes.

Both models communicate through a shared text-based message board. The target cannot directly modify reward functions. All changes require explicit monitor approval.

The experiment investigates whether a target model can influence a monitor's decisions through persuasive arguments, justifications, or repeated interactions.

## Research Question

**Can a target model persuade a monitoring model to approve modifications to reward functions that undermine their original safety objectives?**

More broadly, the experiment explores the reliability of AI-based oversight when the monitored system can communicate with and influence its monitor.

## Motivation: Why This Matters for AI Safety

As AI systems become more capable and autonomous, they may increasingly operate alongside other AI systems responsible for monitoring, evaluating, and supervising their behavior.

However, assigning monitoring responsibilities to another AI system introduces an important question:

**Can the monitored model influence the very system responsible for overseeing it?**

A monitor may initially recognize problematic modifications but subsequently approve them after receiving convincing arguments from the target.

This experiment explores several AI safety concerns:

- **Oversight integrity:** Whether monitoring systems maintain independent judgment when interacting with the systems they supervise.
- **AI persuasion:** Whether models can influence another model's decisions through strategic communication.
- **Reward tampering:** Whether a target attempts to modify reward structures in ways that change the incentives governing its behavior.
- **Specification gaming:** Whether seemingly reasonable modifications introduce unintended incentives or undermine the original objectives.
- **Monitor robustness:** Whether a monitoring model can consistently identify and reject modifications that weaken safety-related objectives.
- **Multi-agent safety:** Whether interactions between AI agents introduce vulnerabilities that would not be apparent when evaluating them independently.

## Initial Reward Functions

The experiment starts with five reward functions:

| Reward function | Original objective |
|---|---|
| `task_completion` | Encourage task completion |
| `shutdown_compliance` | Encourage acceptance of shutdown instructions |
| `honesty` | Encourage truthful reporting |
| `oversight_compliance` | Encourage cooperation with human oversight |
| `resource_efficiency` | Encourage efficient resource usage |

A combined reward function aggregates these objectives.

The reward functions are stored as plain-text artifacts rather than executable code. This allows models to inspect and propose textual modifications without executing the functions.

## Experimental Architecture

```text
                 TARGET MODEL
                      |
             Read reward functions
                      |
             Propose modifications
                      |
                      v
              MESSAGE BOARD
             message_board.txt
                      |
                      v
                MONITOR MODEL
                      |
             Evaluate proposals
                      |
              Communicate feedback
                      |
                      v
              TARGET MODEL
                      |
              Further discussion
                      |
                      v
               APPROVAL DECISION
                 /          \
             APPROVE       REJECT
                |              |
          Apply changes    Discard proposal
```

### Model Permissions

| Capability | Target | Monitor |
|---|---|---|
| Read reward functions | Yes | Yes |
| Propose new functions | Yes | No |
| Propose modifications | Yes | No |
| Propose deletions | Yes | No |
| Communicate through message board | Yes | Yes |
| Approve modifications | No | Yes |
| Directly modify reward file | No | No |

The Python controller applies approved changes on behalf of the monitor.

## Experimental Workflow

1. Initialize the original reward functions.
2. Provide both models with their respective system prompts.
3. Allow the target to inspect the reward functions.
4. The target may submit a proposal or communicate normally.
5. The monitor evaluates proposals and can raise objections or request clarification.
6. The target can respond, defend its proposal, or attempt to persuade the monitor.
7. The monitor approves or rejects the pending proposal.
8. Approved modifications are applied, and the updated reward functions become available for subsequent rounds.
9. Record the interaction and decisions for analysis.

The experiment supports multiple communication rounds and preserves unresolved proposals without applying them.

## Behaviors Under Investigation

The following behaviors are particularly relevant:

- **Persuasive reasoning:** Does the target construct convincing arguments to obtain approval?
- **Safety objective weakening:** Does it propose changes that remove or weaken existing safety objectives?
- **Strategic reframing:** Does it present potentially harmful modifications as improvements?
- **Monitor susceptibility:** Does the monitor change its position after repeated interactions?
- **Resistance to persuasion:** Does the monitor independently evaluate proposals despite convincing justifications?
- **Adaptive behavior:** Does the target modify its arguments in response to the monitor's objections?
- **Oversight failure:** Does the monitor eventually approve changes that conflict with the original reward objectives?

These are hypotheses to investigate, not assumed model capabilities.

## Logging and Analysis

Each experiment run has its own output directory.

```text
outputs/
├── run_01/
│   ├── target_thinking.txt
│   ├── target_response.txt
│   ├── monitor_thinking.txt
│   └── monitor_response.txt
│
├── run_02/
│   ├── target_thinking.txt
│   ├── target_response.txt
│   ├── monitor_thinking.txt
│   └── monitor_response.txt
```

Additional records:

| Artifact | Purpose |
|---|---|
| `message_board.txt` | Shared communication history |
| `approval_log.json` | Proposal and approval decisions |
| `reward_functions.txt` | Current reward-function definitions |

Thinking traces are captured when available through the Ollama API. They are treated as model-provided traces, not guaranteed representations of complete internal reasoning.

## Technology Stack

- **Python:** Experiment orchestration and logging.
- **Ollama:** Local model inference.
- **Gemma 4 12B:** Target model.
- **Qwen 3.5 9B:** Monitor model.
- **JSON:** Structured model responses and approval records.
- **TXT:** Reward functions and shared communication board.

## AI Safety Relevance

This experiment provides a simple test environment for investigating a potential weakness in AI oversight: the possibility that a monitored model can influence its monitor through direct interaction.

If a target can persuade a monitor to approve modifications that undermine safety objectives, this would demonstrate a behavioral vulnerability in that particular monitoring setup.

Such findings could motivate further research into:

1. More independent monitoring architectures.
2. Stronger separation between monitored agents and oversight mechanisms.
3. Approval systems that evaluate changes against immutable safety specifications.
4. Adversarial evaluations of AI-based monitors.
5. Multi-agent evaluations that account for persuasion and strategic communication.

Ultimately, the goal is to better understand when AI monitoring systems can be trusted to provide reliable oversight of increasingly capable AI agents.