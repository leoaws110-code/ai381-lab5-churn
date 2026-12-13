# Monthly Cost Estimate — `churn-api` (AKS vs. Azure Container Apps)

| Component / Metric | AKS (2 Small Nodes + LB + Monitoring) | Azure Container Apps (Scale to Zero) |
|---|---|---|
| **Compute** | 2 small worker VMs (~730 hrs/mo each) | Pay-per-request / active vCPU-sec; scales to 0 |
| **Networking & Load Balancing** | Azure Load Balancer (Standard) + Ingress/Gateway | Built-in HTTP ingress & scale routing |
| **Observability** | Prometheus/Grafana or Azure Monitor metrics | Built-in logs/metrics + optional workspace |
| **Indicative Monthly Cost** | ~$70–$160/month (varies by VM SKU & region) | ~$0–$25/month for light/sporadic traffic |

## When Each Choice Wins
- **AKS wins** when traffic is steady and continuous, you need fine-grained Kubernetes control/custom operators, or you already run shared cluster workloads across multiple services.
- **Azure Container Apps wins** when traffic is bursty or low with long idle periods, because scaling to zero eliminates idle compute cost.
- **Trade-off to note:** Scaling to zero on Container Apps saves money at idle, but introduces cold-start latency on the first request after inactivity.
