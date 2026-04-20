# Agentic AI-Enhanced DevOps Automation

This repository has been adapted into an assignment submission for a legacy e-commerce modernisation scenario. The current codebase is a small React/Vite storefront, and the supporting files in this repo show how it can be analysed, redesigned for cloud-native delivery, and extended with an AI-assisted DevOps agent.

## Repository Contents

- `src/`: current legacy-style storefront UI used as the baseline system
- `docs/assignment2-report.md`: write-up covering all rubric sections
- `docs/architecture-diagrams.md`: "before" and "after" architecture diagrams in Mermaid
- `agent/devops_ai_agent.py`: Python DevOps AI agent
- `agent/sample_data/`: sample CI/CD logs and Kubernetes pod data for demonstrations
- `k8s/`: example Kubernetes manifests for the modernised target design
- `Dockerfile`: container image definition for the frontend

## Assignment Mapping

### 1. Modernisation Analysis

The current repository represents a tightly coupled storefront application with:

- frontend routes, authentication state, cart logic, and checkout flow all bundled into one deployable unit
- hard-coded product data in `src/pages/Home.jsx`
- mock payment processing in `src/pages/Checkout.jsx`
- no backend separation, metrics, tracing, or structured logging

See [docs/assignment2-report.md](/Users/edithchivaraidze/Downloads/Agentic-AI-DevOps-System-main/docs/assignment2-report.md) for the full analysis.

### 2. Cloud-Native Design

The proposed target state breaks the monolith into:

- `frontend-web`
- `catalog-service`
- `cart-order-service`
- `payment-service`
- shared observability and ingress components

The design applies Kubernetes orchestration, 12-Factor configuration, and a blue-green deployment strategy for the payment path.

### 3. DevOps AI Agent

The Python agent supports two assignment-aligned scenarios:

- classify CI/CD failures from logs
- inspect Kubernetes pod status and suggest a fix for `CrashLoopBackOff`

The execution trace explicitly includes:

- a planning step
- a tool call step
- a self-reflection step
- a final answer

Run it with:

```bash
python3 agent/devops_ai_agent.py --mode cicd --input agent/sample_data/ci_cd_failure.log
python3 agent/devops_ai_agent.py --mode k8s --input agent/sample_data/k8s_pod_status.json
```

### 4. Agile Project Management

The report includes:

- product backlog
- INVEST-aligned user stories
- sprint retrospective
- one concrete process improvement

## Local Development

Install the frontend dependencies:

```bash
npm install
npm run dev
```

Build the frontend:

```bash
npm run build
```

## Evidence to Submit

For the assignment submission, include:

- repository link
- PDF version of the report from `docs/assignment2-report.md`
- screenshots of the agent running in both modes
- screenshots or exports of the diagrams from `docs/architecture-diagrams.md`
- Kubernetes manifests from `k8s/`
- this README as repository documentation evidence

## Notes

- The current repo is intentionally small, so the report treats it as the legacy baseline and proposes a realistic enterprise-scale target architecture.
- The Kubernetes files are reference manifests for the modernised design rather than an already-deployed production cluster.
