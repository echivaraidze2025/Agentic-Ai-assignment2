# DevOps AI Agent

This folder contains a simple Python-based DevOps agent designed for the assignment rubric.

## Features

- planning step
- tool call step
- self-reflection step
- final answer

## Modes

- `cicd`: classify CI/CD log failures
- `k8s`: inspect Kubernetes pod status and recommend a fix for `CrashLoopBackOff`

## Usage

```bash
python3 devops_ai_agent.py --mode cicd --input sample_data/ci_cd_failure.log
python3 devops_ai_agent.py --mode k8s --input sample_data/k8s_pod_status.json
```

## Why this design

The agent is dependency-light so it can run in restricted environments, but it still follows an agentic workflow that is easy to demonstrate during marking.
