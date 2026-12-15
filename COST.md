# Monthly Cost Estimate: AKS vs. Azure Container Apps

| Component / Option | AKS (2 Small Nodes + LB + Monitoring) | Azure Container Apps (Scale to Zero) |
| --- | --- | --- |
| Compute (nodes / vCPU & memory) | ~$60 – $95 / mo (2 small nodes running 24/7) | ~$0 – $15 / mo (scales to zero when idle) |
| Load Balancer / Ingress | ~$15 – $25 / mo (Azure Load Balancer / Gateway) | Included / minimal consumption overhead |
| Monitoring (Prometheus / Grafana / Logs) | ~$10 – $25 / mo (metrics/logs retention) | ~$0 – $10 / mo (lightweight log/metric usage) |
| **Estimated Monthly Total** | **~$85 – $145 / month** | **~$0 – $25 / month** |

## When Each Option Wins

1. **Azure Container Apps** wins for low-traffic, spiky, or cost-sensitive academic/early-stage workloads because scaling to zero eliminates idle compute spend while keeping deployment simple.
2. **AKS** wins when you need full Kubernetes control, custom operators/CRDs, consistent low-latency warm pods under steady traffic, or complex multi-workload cluster isolation.
3. For a small `churn-api` service with intermittent traffic, Azure Container Apps is usually far cheaper, whereas AKS becomes worthwhile once traffic is steady and Kubernetes-native customization is required.
