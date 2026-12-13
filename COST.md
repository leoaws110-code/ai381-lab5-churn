# Cost Estimation — `churn-api` (Lab 5)

## 1. Workload & Autoscaling Profile
- **Deployment:** `churn-api` in namespace `default` (port `8000`, local port-forward on `8080`)
- **HPA Target:** CPU utilization target `70%`, `minReplicas: 1`, `maxReplicas: 4`
- **Observed Behavior:** Baseline CPU around `2%–3%`, reaching `39%` under sustained concurrent `/predict` requests with `1` active replica (`1/1 Running`).

## 2. Local vs. Cloud Reference Estimate
- **Local Minikube / WSL2:** `$0.00/month` direct cloud cost (uses local laptop CPU and memory).
- **Indicative Small Cloud Node (e.g., 2 vCPU / 4–8 GB RAM, ~730 hrs/month):**
  - Steady state (`1` replica): roughly `$15–$35/month` depending on cloud provider, region, and managed cluster fees.
  - Burst scaling (`up to 4` replicas): scales horizontally when CPU approaches/exceeds target utilization, then scales back down once load drops.

## 3. Cost Optimization Notes
- Keep `minReplicas: 1` for light or bursty traffic to avoid paying for idle extra replicas.
- Tune CPU/memory requests and limits so HPA reflects actual inference load.
- Use sensible scale-down stabilization windows to prevent rapid scale-up/scale-down flapping.
