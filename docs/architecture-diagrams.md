# Architecture Diagrams

The following diagrams can be recreated in Draw.io or Lucidchart for the final submission screenshots. These Mermaid versions are included in the repository so the architecture is version-controlled.

## Before: Legacy Architecture

```mermaid
flowchart LR
    U["Customer Browser"] --> F["Single React/Vite Storefront\nLogin + Catalog + Cart + Checkout"]
    F --> S["In-Browser State\nUser Session + Cart Totals"]
    F --> M["Mock Product Data\nHard-coded in UI"]
    F --> P["Mock Payment Logic\nsetTimeout in Checkout"]
    F -. no metrics .-> O["Observability Gap"]
    F -. no central logs .-> O
    F -. no traces .-> O
```

## After: Cloud-Native Target Architecture

```mermaid
flowchart LR
    U["Customer Browser"] --> CDN["CDN / Ingress"]
    CDN --> WEB["frontend-web"]
    WEB --> CAT["catalog-service"]
    WEB --> ORD["cart-order-service"]
    ORD --> PAY["payment-service"]
    ORD --> REDIS["Redis"]
    CAT --> PG["PostgreSQL"]
    ORD --> PG
    PAY --> PG
    ORD --> WORKER["notification-worker"]

    subgraph K8S["Kubernetes Cluster"]
        WEB
        CAT
        ORD
        PAY
        WORKER
        REDIS
        PG
    end

    subgraph OBS["Observability"]
        OTEL["OpenTelemetry Collector"]
        PROM["Prometheus"]
        GRAF["Grafana"]
        LOKI["Loki"]
    end

    WEB --> OTEL
    CAT --> OTEL
    ORD --> OTEL
    PAY --> OTEL
    OTEL --> PROM
    OTEL --> LOKI
    PROM --> GRAF
    LOKI --> GRAF
```

## Deployment View

```mermaid
flowchart TB
    TR["Ingress Traffic"] --> BG["Blue-Green Switch"]
    BG --> BLUE["payment-service-blue"]
    BG --> GREEN["payment-service-green"]
    HPA["Horizontal Pod Autoscaler"] --> WEB["frontend-web"]
    HPA --> CAT["catalog-service"]
    HPA --> ORD["cart-order-service"]
```
