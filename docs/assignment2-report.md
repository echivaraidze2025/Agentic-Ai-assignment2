# Assignment 2 Report: Agentic AI-Enhanced DevOps Automation

## 1. Modernisation Analysis

### Selected Legacy System

The selected legacy system is the e-commerce storefront in this repository. Although implemented with React/Vite, it behaves like a legacy monolith because product browsing, login state, cart logic, checkout flow, and payment confirmation are all bundled into a single deployable application. Business logic is embedded inside UI components, which makes the system easy to demo but difficult to scale and operate as a real production platform.

### Current Architecture

The current architecture is a single-page frontend application with the following characteristics:

- routing is handled inside one application entry point in `src/App.jsx`
- authentication state, cart state, totals, and checkout behavior are managed inside `src/context/AppContext.jsx`
- catalog data is hard-coded in `src/pages/Home.jsx`
- payment handling is mocked in `src/pages/Checkout.jsx` using a local timeout instead of a real payment service
- there is no separate API, database, cache, queue, or deployment boundary

### Scalability Bottlenecks

The main scalability bottlenecks are:

1. Tight coupling. All user-facing functions are deployed together, so a change in checkout or login requires redeploying the full application.
2. No independent scaling. High traffic on product browsing cannot be scaled separately from checkout.
3. In-memory state only. Cart and session data live in the browser state, so there is no resilient shared backing service.
4. No backend abstraction. Product data and payment behavior are embedded in frontend code, preventing reuse by mobile apps or external integrations.
5. No fault isolation. A failure in one area would affect the whole customer journey because everything is part of one application flow.

### Deployment Bottlenecks

The deployment bottlenecks are:

1. Single release unit. A minor change to pricing, cart logic, or payment UI requires a full application redeploy.
2. No progressive delivery. The current setup does not support blue-green, canary, or rolling validation of risky changes.
3. No environment separation strategy. The repository has no clear runtime config, secret management, or service endpoint separation for dev, test, and prod.
4. No infrastructure manifests. There are no Docker, Kubernetes, or pipeline files in the original state, making repeatable deployment difficult.

### Observability Gaps

The system lacks production-grade observability in several areas:

- no application logs for login, cart actions, checkout submission, or payment completion
- no metrics such as request rate, checkout success rate, cart abandonment, or page latency
- no distributed tracing between frontend, catalog, order, and payment operations
- no alerting thresholds for errors, slow responses, or failed deployments
- no audit trail for configuration changes or failed releases

### Before Diagram Summary

The current "before" architecture is a single frontend monolith serving all e-commerce functions with no operational telemetry and no backend service separation. The detailed diagram is in [docs/architecture-diagrams.md](/Users/edithchivaraidze/Downloads/Agentic-AI-DevOps-System-main/docs/architecture-diagrams.md).

## 2. Cloud-Native Design

### Target Microservices Architecture

The improved architecture decomposes the system into the following services:

- `frontend-web`: serves the React storefront and calls backend APIs
- `catalog-service`: manages product catalog and search data
- `cart-order-service`: manages cart state, orders, and checkout orchestration
- `payment-service`: handles payment authorization and callback processing
- `notification-worker`: asynchronous order notification and confirmation tasks
- `postgres`: persistent transactional store
- `redis`: short-lived cart/session cache
- `observability stack`: Prometheus, Grafana, Loki, and OpenTelemetry collector

### Kubernetes Orchestration

Kubernetes is used to orchestrate and scale the system:

- each service runs as a separate `Deployment`
- `Services` expose stable internal networking
- an `Ingress` exposes the public storefront
- `HorizontalPodAutoscaler` scales catalog and frontend services based on CPU and request traffic
- readiness probes prevent traffic from reaching unhealthy pods
- liveness probes restart failed containers automatically
- separate namespaces can isolate dev, test, and prod environments

### 12-Factor App Principles

Two required 12-Factor principles are addressed directly:

#### Config Management

- configuration is externalised using `ConfigMap` objects for non-secret environment variables
- secrets such as database credentials and payment API keys are stored in Kubernetes `Secret` objects
- service URLs are injected by environment variables rather than hard-coded into source files

#### Backing Services

- PostgreSQL and Redis are treated as attached resources, not embedded in application code
- services connect using environment variables so backing services can be swapped per environment
- this enables the same codebase to run consistently in development, staging, and production

### Deployment Model

The selected deployment strategy is **Blue-Green deployment** for the payment path.

#### Justification

1. Payment is high risk. Even small regressions can break revenue collection.
2. Blue-Green allows full environment validation before switching live traffic.
3. Rollback is faster and safer because traffic can be redirected to the stable environment immediately.
4. It supports stakeholder demos and lecturer screenshots clearly because two environments can be shown side by side.

Rolling updates may still be used for lower-risk services such as the catalog service, but Blue-Green is the primary recommended model for customer-critical components.

## 3. Build a DevOps AI Agent

### Selected Agent Use Case

The implemented Python agent supports two use cases, either of which satisfies the assignment:

1. Analyse CI/CD logs to classify failure reasons
2. Inspect Kubernetes pod status and suggest a fix for `CrashLoopBackOff`

### Agent Design

The script `agent/devops_ai_agent.py` uses an explicit agentic workflow with four stages:

1. **Planning**
   The agent states what it is about to inspect and what evidence it needs.
2. **Tool Call**
   The agent reads the input file as its tool action and extracts relevant signals.
3. **Self-Reflection**
   The agent checks whether its first diagnosis is well-supported or whether another cause is more likely.
4. **Final Answer**
   The agent returns a classification, evidence, and recommended remediation steps.

### Example Outcome

For the sample CI/CD log, the agent classifies the failure as a dependency/build configuration problem because the log shows unresolved frontend imports. For the sample Kubernetes data, the agent identifies a configuration issue causing `CrashLoopBackOff`, linked to a missing required environment variable.

## 4. Agile Project Management

### Product Backlog

| Backlog Item | Priority | Description |
|---|---:|---|
| Analyse current storefront architecture | High | Identify bottlenecks and observability gaps |
| Design target microservices platform | High | Produce future-state architecture and deployment design |
| Create Kubernetes manifests | High | Define example Deployments, Services, ConfigMaps, and Ingress |
| Build DevOps AI agent | High | Implement planning, tool, reflection, and final answer flow |
| Prepare sample logs and pod data | Medium | Supply reproducible agent inputs |
| Update README and submission guidance | Medium | Improve access control and documentation evidence |
| Prepare screenshots and PDF export | Medium | Create final submission artifacts |

### User Stories

1. As a DevOps engineer, I want CI/CD failures classified automatically so that I can reduce mean time to resolution.
2. As a platform engineer, I want Kubernetes pod failures explained with suggested fixes so that I can restore services faster.
3. As a release manager, I want blue-green deployment support so that risky payment changes can be rolled out safely.
4. As a product owner, I want a cloud-native architecture plan so that the legacy storefront can scale during peak demand.

### INVEST Check

- **Independent**: each story can be worked on separately
- **Negotiable**: implementation details can change without rewriting the business goal
- **Valuable**: each story provides operational or business benefit
- **Estimable**: each item is small enough to size
- **Small**: each story can fit within a short sprint
- **Testable**: acceptance can be checked through logs, manifests, and script output

### Sprint Retrospective

#### What went well

- Keeping the repo structure simple made it easy to connect the current app to the future-state design.
- Using sample data made the AI agent repeatable and demo-friendly.

#### What did not go well

- The original repository lacked DevOps artifacts, so more setup work was needed before implementation.
- The original README was generic and did not explain the purpose of the project.

#### Process improvement made

One process improvement was introducing a rubric-to-file mapping at the start of the sprint. This ensured every marking criterion had a corresponding artifact in the repository, reducing last-minute gaps and making the final submission easier to verify.

## Conclusion

This project demonstrates how a tightly coupled e-commerce application can be modernised into a cloud-native platform with Kubernetes orchestration, externalised configuration, safer deployment practices, and an AI-assisted DevOps troubleshooting agent. The combination of architecture analysis, platform design, agent implementation, and Scrum evidence satisfies the major requirements of the assignment.
