# 🚀 Secretless Python v2 Azure Functions CI/CD Pipeline on Azure Container Apps
☁️ Azure | 🏗️ Terraform | 🐳 Docker | 🔐 Entra ID OIDC | 🤖 GitHub Actions | 🐍 Python v2

Automated containerized **Python v2 Azure Functions** deployment to **Microsoft Azure Container Apps** using **Terraform (IaC)**, **Docker**, **GitHub Container Registry (`ghcr.io`)**, and **GitHub Actions**. This project demonstrates an event-driven serverless Function runtime decoupled from infrastructure code and delivered through a fully automated, passwordless CI/CD pipeline where every push to `main` builds an immutable container image and rolls out a live revision automatically.

---

## 📌 Overview

This lab provisions storage-backed serverless container infrastructure declaratively with Terraform and automates application delivery using GitHub Actions and OpenID Connect (OIDC) Workload Identity Federation—eliminating stored client secrets completely.

**Project Goals:**
- Provision Azure Container Apps and Azure Storage dependencies declaratively using **Terraform** (`infra/`)
- Package a **Python 3.11 Azure Functions v2** app (`func-app/`) onto the official `mcr.microsoft.com/azure-functions/python:4-python3.11` runtime image
- Implement **zero-secret authentication** between GitHub Actions and Azure via **Microsoft Entra ID OIDC** with least-privilege RBAC scoped to the lab resource group
- Publish commit-tagged images to **GitHub Container Registry (`ghcr.io`)**
- Automate zero-downtime container revision rollouts on every push to `main`

---

## 🏗️ Architecture Diagram

![Secretless Python v2 Azure Functions CI/CD Architecture](./architecture-diagram.jpeg)

**How It Works:**
- `infra/main.tf` provisions and tracks the Azure Resource Group, Storage Account (`AzureWebJobsStorage`), Container Apps Environment, and Container App declaratively in `eastus`.
- `func-app/` isolates the Python v2 application code (`function_app.py`, `host.json`, `requirements.txt`) and `Dockerfile` from Terraform state files.
- `.github/workflows/deploy.yml` builds and pushes the container image from `./func-app` to `ghcr.io`, authenticates via Entra ID OIDC (`github-oidc-functions`), and updates `ca-krishfunc-cicd` on every push to `main`.

---

## ⚙️ Tech Stack

- **Microsoft Azure Container Apps** (Serverless Consumption Plan)
- **Azure Functions v2 Runtime** (`mcr.microsoft.com/azure-functions/python:4-python3.11`)
- **Azure Storage Account** (Functions Host coordination, distributed locks & metadata)
- **Terraform** (Infrastructure as Code)
- **Docker** (Multi-process .NET Functions Host + Python gRPC Worker)
- **GitHub Container Registry (`ghcr.io`)**
- **GitHub Actions** (CI/CD Automation)
- **Microsoft Entra ID OIDC** (Workload Identity Federation)
- **Python 3.11**

---

## 🏗️ Part 1 — Infrastructure Provisioning with Terraform

Before automating application deployments, the underlying cloud environment was provisioned declaratively in `eastus` from `infra/`:

1. Created Resource Group **`rg-krishfunc-cicd`**
2. Provisioned Azure Storage Account **`stkrishfuncjq5p29`** and injected its connection string via `AzureWebJobsStorage`
3. Provisioned Container Apps Environment **`cae-krishfunc-cicd`**
4. Deployed Container App **`ca-krishfunc-cicd`** with external HTTPS ingress on port `80` and `EnableWorkerIndexing` enabled

> **Architecture Decision:** Pivoted from a Consumption (`Y1`) App Service Plan to **Azure Container Apps** to bypass regional `0`-instance VM quota limits while preserving the native Azure Functions v2 programming model, extension bundles, and gRPC worker indexing.

---

## 🔐 Part 2 — Secretless Authorization Setup (Entra ID OIDC)

Instead of storing long-lived service principal passwords (`AZURE_CLIENT_SECRET`), authentication is secured using **OpenID Connect (OIDC) Workload Identity Federation** isolated to this repository:

- **Entra ID App Registration:** `github-oidc-functions` (assigned `Contributor` RBAC scoped strictly to `rg-krishfunc-cicd`)
- **Federated Credential Subject:** `repo:Krishnadeep1313@316741832/azure-functions-cicd@1494508483:ref:refs/heads/main`
- **GitHub Actions Repository Secrets (Non-Secret Identifiers Only):**
  - `AZURE_CLIENT_ID`
  - `AZURE_TENANT_ID`
  - `AZURE_SUBSCRIPTION_ID`

At runtime, GitHub Actions mints a single-use JSON Web Token (JWT) scoped strictly to the `main` branch and exchanges it with Entra ID for a short-lived Azure access token—leaving zero static credentials stored in GitHub.

---

## 🤖 Part 3 — CI/CD Pipeline Integration

**Workflow Location:** `.github/workflows/deploy.yml`

**Trigger:** `Push → main` branch

**What the Pipeline Does:**
1. Checks out the repository code (`actions/checkout@v4`)
2. Logs in to `ghcr.io` and builds the Python Function Docker image from `context: ./func-app` tagged with `${{ github.sha }}` for 1:1 commit traceability
3. Pushes the immutable image to GitHub Container Registry
4. Authenticates to Azure passwordlessly via `azure/login@v2` using Entra ID OIDC
5. Runs `az containerapp update` to roll out a new live revision on `ca-krishfunc-cicd`

---

## 🧪 Part 4 — Testing & Live Validation

To validate end-to-end automation, `func-app/function_app.py` was updated with a custom Arrakis-themed **Dune: Part Three (December 18, 2026)** live countdown UI route (`/api/dune`) alongside JSON API endpoints (`/api/hello` and `/api/health`).

**Test Process:**

```bash
git add func-app/function_app.py
git commit -m "Add Dune: Part Three countdown endpoint at /api/dune"
git push origin main
```

**After Pushing:**
1. GitHub Actions triggers automatically on the `main` push.
2. Docker packages the updated Python v2 Function app and publishes it to `ghcr.io`.
3. Azure Container Apps pulls the new public image and activates the updated revision with zero manual portal steps.

---

## 🌐 Live Endpoints

👉 **[Dune: Part Three Live Countdown (`/api/dune`)](https://ca-krishfunc-cicd.thankfulmushroom-0040544c.eastus.azurecontainerapps.io/api/dune)**  
👋 **Greeting JSON API (`/api/hello`):** `https://ca-krishfunc-cicd.thankfulmushroom-0040544c.eastus.azurecontainerapps.io/api/hello`  
🩺 **Health Check Endpoint (`/api/health`):** `https://ca-krishfunc-cicd.thankfulmushroom-0040544c.eastus.azurecontainerapps.io/api/health`

---

## 👨🏽‍💻 Author

**Krishnadeep Chudasama**  
Cloud | Infrastructure | DevOps & Automation  
- **GitHub:** [https://github.com/Krishnadeep1313](https://github.com/Krishnadeep1313)
- **Repository:** [https://github.com/Krishnadeep1313/azure-functions-cicd](https://github.com/Krishnadeep1313/azure-functions-cicd)
