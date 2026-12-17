# Data Analysis Agent & Agent Evaluation System

A data analysis agent, built together with an evaluation system for AI
agents. The evaluation system tests and improves the quality of the
agent's output, and it also evaluates the **path the agent takes** to
get there, to make sure the agent does not get stuck in a loop or repeat
steps unnecessarily.

------------------------------------------------------------------------

## Why this project exists

An agent can reach a correct-looking answer and still be a poor agent:
it may loop, repeat the same step, or take a long route to a simple
result. Checking only the final answer misses all of that. This project
evaluates two things:

1.  **Output quality:** is what the agent produced good?
2.  **Trajectory (path) quality:** did the agent get there sensibly,
    without loops or wasted, repeated steps?

------------------------------------------------------------------------