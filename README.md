<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
    <img alt="Reggie Jones powering up: Infrastructure Security Engineer II, training in the cloud on AWS, GCP and Azure. Power level over 9000. Secure-by-default is my fighting style." src="assets/header-dark.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/reginald-jones-297093124/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-Reggie%20Jones-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"></a>
  <a href="https://rjportfoliosite.reggiestestdomain.com/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-Visit-1d4ed8?style=for-the-badge&logo=googlechrome&logoColor=white"></a>
  <a href="#signature-techniques"><img alt="Power level over 9000" src="https://img.shields.io/badge/Power%20Level-Over%209000-f97316?style=for-the-badge&logo=lightning&logoColor=white"></a>
</p>

---

## ⚡ Fighter profile

I'm an **Infrastructure Security Engineer II**. I secure cloud infrastructure, container platforms, CI/CD pipelines and infrastructure-as-code across **AWS and GCP**.

My roots are in **DevOps, Linux, automation and platform engineering**, and I bring that builder's mindset to security: **secure-by-default systems**, least-privilege identity, and security that runs *inside* the engineering workflow instead of showing up as a final checkpoint.

| Scouter data | |
|---|---|
| 🌍 **Home worlds** | AWS · GCP · Azure |
| 🎯 **Specialty** | IAM & least privilege · IaC security · Kubernetes hardening · CI/CD hardening · policy-as-code |
| 💊 **Signature move** | Reusable, secure-by-default Terraform modules: capsules you pop to deploy a whole stack |
| 🤖 **Side quests** | AI assistants ([MALIK-AI](https://github.com/rjones18/MALIK-AI), JARVIS-inspired) and a lot of Pokémon apps |
| 📍 **Current saga** | Rolling [terraform-policy-gate](https://github.com/rjones18/terraform-policy-gate) out across my modules · leveling MALIK-AI up into a secure, voice-driven agent |

---

## 🐉 Choose your saga

<table>
<tr>
<td width="50%" valign="top">

### 🛡️ Fellow security engineer?
Check out **[terraform-policy-gate](https://github.com/rjones18/terraform-policy-gate)**: Checkov plus custom OPA/Rego policies, severity thresholds, and risk exceptions **that expire**. PRs welcome.

</td>
<td width="50%" valign="top">

### 🎮 Just here for fun?
Play the daily **Who's that Pokémon?** in my **[Pokédex](https://github.com/rjones18/GCP-App-Engine-Pokemon-Flask-App)**, build a team, or check the sky over your city on **[ClimateCanvas](https://climate-canvas.reggietestgcpdomain.com)**.

</td>
</tr>
</table>

---

## 📟 Scouter

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/scouter-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/scouter-light.svg">
    <img alt="Scouter reading my power level from live GitHub stats: contributions, active repositories, Terraform modules, certifications and top languages" src="assets/scouter-dark.svg" width="640">
  </picture>
</p>
<p align="center"><sub>Read daily from live GitHub data by a GitHub Action in this repo (no third-party stats service). The formula is on the card: no made-up numbers.</sub></p>

---

<a id="signature-techniques"></a>

## 💥 Signature techniques

<table>
<tr>
<td width="50%" valign="top">

### 🛡️ [terraform-policy-gate](https://github.com/rjones18/terraform-policy-gate)
`Power level 9001+` · **Final Flash firewall**
A reusable GitHub Action that **blocks insecure Terraform before it merges**: Checkov plus custom OPA/Rego policies (pinning, secrets, open ports, tagging on AWS, GCP and Azure), PR comments that update in place, and risk exceptions with expiry dates.
<br>`Python` `OPA/Rego` `Checkov` `GitHub Actions`

</td>
<td width="50%" valign="top">

### 🤖 [MALIK-AI](https://github.com/rjones18/MALIK-AI)
`Power level 8000` · **Instant Transmission assistant**
My personal AI assistant, inspired by JARVIS and powered by OpenAI, running on **ECS Fargate** behind an ALB, secrets in **Secrets Manager**, and shipped with Terraform and GitHub Actions.
<br>`Python` `AWS ECS` `Terraform` `AI`

</td>
</tr>
<tr>
<td valign="top">

### 🎮 [Pokédex](https://github.com/rjones18/GCP-App-Engine-Pokemon-Flask-App) · [live](https://pythonapp.reggietestgcpdomain.com)
`Power level 7500` · **The scouter for Pokémon**
Every Pokémon and Mega Evolution, with moves, stat potential (IVs/EVs), type matchups, a **team builder**, a browse grid and a daily **Who's that Pokémon?** quiz. Deployed to **App Engine** with a no-traffic → smoke test → promote pipeline.
<br>`Python` `Flask` `GCP` `Cloud Build`

</td>
<td valign="top">

### 🌦️ [ClimateCanvas](https://github.com/rjones18/GCP-Cloud-Run-Golang-App) · [live](https://climate-canvas.reggietestgcpdomain.com)
`Power level 7000` · **Weather Kamehameha**
Weather, a 24-hour and 5-day forecast, and air quality for any city, with a sky that changes with the weather. A Go app on **Cloud Run** in an 18 MB distroless container, deployed by **Terraform**.
<br>`Go` `Cloud Run` `Terraform` `Firebase`

</td>
</tr>
<tr>
<td valign="top">

### 🔥 [Translator Torch](https://github.com/rjones18/Translator-Torch)
`Power level 5000` · **Universal translator**
AI-powered language translation using Python and AWS services, with the infrastructure in Terraform.
<br>`Python` `AWS` `Terraform`

</td>
<td valign="top">

### 🩸 [Red Team / Blue Team capstone](https://github.com/rjones18/Red-Team-Blue-Team-Capstone-Project)
`Power level 5000` · **Fought on both sides**
I attacked a target as a red-team operator, then switched sides to detect the attack in Kibana from Metricbeat logs.
<br>`Kali` `ELK` `Incident response`

</td>
</tr>
</table>

---

## 🔥 My fighting style

> Security isn't the final boss. It's in every training session.

```mermaid
flowchart LR
  A["🧭 Design<br/>threat model first"] --> B["🛡️ Secure<br/>least privilege, policy-as-code"]
  B --> C["🤖 Automate<br/>Terraform, CI/CD"]
  C --> D["🚀 Deploy<br/>no-traffic → smoke test → promote"]
  D --> E["👁️ Observe<br/>logs, alerts, feedback"]
  E -. "lessons learned" .-> A
  classDef step fill:#1e3a8a,stroke:#f97316,stroke-width:2px,color:#fef3c7
  class A,B,C,D,E step
```

---

## 🥋 Moves list

<details open>
<summary><b>☁️ Cloud, IaC & security</b></summary>
<br>
<p>
  <img alt="AWS" title="AWS" src="https://raw.githubusercontent.com/github/explore/main/topics/aws/aws.png" width="44" />
  <img alt="Google Cloud" title="Google Cloud" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/googlecloud/googlecloud-original.svg" width="44" />
  <img alt="Azure" title="Azure" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/azure/azure-original.svg" width="44" />
  <img alt="Terraform" title="Terraform" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/terraform/terraform-original.svg" width="44" />
  <img alt="Packer" title="Packer" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/packer/packer-original-wordmark.svg" width="44" />
  <img alt="Ansible" title="Ansible" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/ansible/ansible-original.svg" width="44" />
</p>

**Focus:** IAM & least privilege · cloud security controls · IaC security · policy-as-code (OPA/Rego, Checkov) · keyless CI/CD (OIDC / Workload Identity) · multi-cloud governance
</details>

<details>
<summary><b>📦 Containers & orchestration</b></summary>
<br>
<p>
  <img alt="Docker" title="Docker" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/docker/docker-original.svg" width="44" />
  <img alt="Kubernetes" title="Kubernetes" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/kubernetes/kubernetes-plain.svg" width="44" />
  <img alt="Helm" title="Helm" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/helm/helm-original.svg" width="44" />
</p>
</details>

<details>
<summary><b>🔁 CI/CD & automation</b></summary>
<br>
<p>
  <img alt="Git" title="Git" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/git/git-original.svg" width="44" />
  <img alt="GitHub Actions" title="GitHub Actions" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/githubactions/githubactions-original.svg" width="44" />
  <img alt="GitLab" title="GitLab" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/gitlab/gitlab-original.svg" width="44" />
  <img alt="CircleCI" title="CircleCI" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/circleci/circleci-plain.svg" width="44" />
  <img alt="Azure DevOps" title="Azure DevOps" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/azuredevops/azuredevops-original.svg" width="44" />
</p>
</details>

<details>
<summary><b>🧠 Languages & frameworks</b></summary>
<br>
<p>
  <img alt="Python" title="Python" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/python/python-original.svg" width="44" />
  <img alt="Go" title="Go" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/go/go-original.svg" width="44" />
  <img alt="Bash" title="Bash" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/bash/bash-original.svg" width="44" />
  <img alt="Flask" title="Flask" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/flask/flask-original.svg" width="44" />
  <img alt="Gin" title="Gin" src="https://raw.githubusercontent.com/gin-gonic/logo/master/color.svg" width="44" />
  <img alt="pandas" title="pandas" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/pandas/pandas-original.svg" width="44" />
  <img alt="JavaScript" title="JavaScript" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/javascript/javascript-original.svg" width="44" />
  <img alt="HTML" title="HTML" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/html5/html5-original.svg" width="44" />
  <img alt="CSS" title="CSS" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/css3/css3-original.svg" width="44" />
</p>
</details>

<details>
<summary><b>🖥️ Operating systems & datastores</b></summary>
<br>
<p>
  <img alt="Linux" title="Linux" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/linux/linux-original.svg" width="44" />
  <img alt="Windows" title="Windows" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/windows11/windows11-original.svg" width="44" />
  <img alt="MySQL" title="MySQL" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/mysql/mysql-original.svg" width="44" />
  <img alt="PostgreSQL" title="PostgreSQL" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/postgresql/postgresql-original.svg" width="44" />
  <img alt="MongoDB" title="MongoDB" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/mongodb/mongodb-original.svg" width="44" />
  <img alt="Firebase" title="Firebase" src="https://raw.githubusercontent.com/devicons/devicon/master/icons/firebase/firebase-plain.svg" width="44" />
</p>
</details>

---

<a id="capsule-collection"></a>

## 💊 Capsule collection

Reusable, production-focused Terraform modules: pop one open and a secure piece of infrastructure appears. Clear inputs, sensible defaults, real-world examples, and my own apps run on them.

| Cloud | Capsule | What pops out |
|---|---|---|
| ☁️ AWS | [VPC](https://github.com/rjones18/AWS-VPC-TERRAFORM-MODULE) | Multi-AZ networking: subnets, routing, NAT |
| ☁️ AWS | [EKS](https://github.com/rjones18/AWS-EKS-TERRAFORM-MODULE) | Kubernetes clusters with opinionated, secure defaults |
| ☁️ AWS | [ECS](https://github.com/rjones18/AWS-ECS-TERRAFORM-MODULE) | ECS clusters and services for containers (powers MALIK-AI) |
| ☁️ AWS | [App Runner](https://github.com/rjones18/AWS-APPRUNNER-TERRAFORM-MODULE) | Simple container deployments on App Runner |
| ☁️ AWS | [DMS](https://github.com/rjones18/AWS-DMS-TERRAFORM-MODULE) | Database Migration Service replication |
| 🌐 GCP | [VPC](https://github.com/rjones18/GCP-VPC-TERRAFORM-MODULE) | Multi-region networking: subnets, routing |
| 🌐 GCP | [Cloud Run](https://github.com/rjones18/GCP-CLOUDRUNNER-TERRAFORM-MODULE) | Serverless containers (powers ClimateCanvas) |
| 🌐 GCP | [GKE](https://github.com/rjones18/GCP-GKE-TERRAFORM-MODULE) | Kubernetes clusters with opinionated defaults |
| 🔷 Azure | [VNet](https://github.com/rjones18/AZURE-VNET-TERRAFORM-MODULE) | 🏋️ *In the Hyperbolic Time Chamber*, with AKS, App Service and Container Apps next |

---

## 📜 Battle log

My most recently updated projects, refreshed daily:

<!-- MISSION-LOG:START -->
| Battle | Ki type | Last training | Briefing |
|---|---|---|---|
| [**GCP-Cloud-Run-Golang-App**](https://github.com/rjones18/GCP-Cloud-Run-Golang-App) | HCL | Dec 12, 2026 | In this project, I have proficiently executed the deployment of a containerized Golang… |
| [**GCP-App-Engine-Pokemon-Flask-App**](https://github.com/rjones18/GCP-App-Engine-Pokemon-Flask-App) | Python | Dec 11, 2026 | IIn this project, I developed a Python-based Flask web application that retrieves and d… |
| [**terraform-policy-gate**](https://github.com/rjones18/terraform-policy-gate) | Python | Dec 8, 2026 | Reusable GitHub Action that gates Terraform PRs with Checkov + custom OPA/Rego policies… |
| [**scripts**](https://github.com/rjones18/scripts) | Go | Dec 8, 2026 | Utility scripts for AWS, Azure, Bash, PowerShell and Go automation |
| [**AWS-Project-VPC**](https://github.com/rjones18/AWS-Project-VPC) | HCL | Sep 30, 2026 | — |
<!-- MISSION-LOG:END -->

<details>
<summary><b>📚 More battles by cloud</b></summary>

**☁️ AWS**
- [AWS Kubernetes cluster pipeline](https://github.com/rjones18/AWS-Kubernetes-Cluster-Pipeline): Terraform, Ansible and Bash
- [EKS language translator app](https://github.com/rjones18/AWS-EKS-Python-Language-Translator-App): Python on EKS
- [Lambda + Postgres](https://github.com/rjones18/AWS-LAMBDA-POSTGRES): serverless Python with RDS
- [WordPress on AWS with Terraform](https://github.com/rjones18/Terraform-Wordpress-Website-AWS)

**🌐 GCP**
- [GKE Pokémon app](https://github.com/rjones18/GCP-GKE-Pokemon-App): Terraform and Kustomize
- [WordPress on GCP with Terraform](https://github.com/rjones18/Terraform-Wordpress-Website-GCP)

**🔷 Azure**
- [Azure Kubernetes pipeline](https://github.com/rjones18/Azure-Kubernetes-Cluster-Pipeline): Terraform and Bash
- [WordPress on Azure with Terraform](https://github.com/rjones18/Terraform-Wordpress-Website-Azure)

**🧰 Toolbox**
- [scripts](https://github.com/rjones18/scripts): Bash, PowerShell, Go and AWS SDK utilities in one place
</details>

---

## 🏆 Tournament titles

**12 titles won:** AWS ×4 (including DevOps Engineer Professional) · Azure ×5 (including DevOps Engineer Expert and Security Engineer) · Google Cloud · CKA · Security+

<p>
  <img alt="AWS Certified Solutions Architect – Associate" title="AWS Certified Solutions Architect – Associate" src="https://github.com/rjones18/rjones18/assets/64709385/396f7f41-1bcd-4c15-ae5c-febecfe9b037" width="84" height="84" />
  <img alt="AWS Certified Developer – Associate" title="AWS Certified Developer – Associate" src="https://github.com/rjones18/rjones18/assets/64709385/1268b257-0a0c-4f6b-9937-7734a00bd15f" width="84" height="84" />
  <img alt="AWS Certified CloudOps Engineer – Associate" title="AWS Certified CloudOps Engineer – Associate" src="https://github.com/user-attachments/assets/96204c3f-368d-4dd4-b9cd-19d0c3285c07" width="84" height="84" />
  <img alt="AWS Certified DevOps Engineer – Professional" title="AWS Certified DevOps Engineer – Professional" src="https://github.com/user-attachments/assets/5c43a1b9-eb8a-4b51-9d22-2c15f721eda0" width="84" height="84" />
  <img alt="Google Cloud Certified Associate Cloud Engineer" title="Google Cloud Certified Associate Cloud Engineer" src="https://github.com/rjones18/rjones18/assets/64709385/9f631105-815c-48f7-bc69-a80264a7697d" width="84" height="84" />
  <img alt="Microsoft Certified: Azure Fundamentals" title="Microsoft Certified: Azure Fundamentals" src="https://github.com/rjones18/rjones18/assets/64709385/c5c3c934-1c51-407f-af99-e3ec5251fea9" width="84" height="84" />
  <img alt="Microsoft Certified: Azure Administrator Associate" title="Microsoft Certified: Azure Administrator Associate" src="https://github.com/rjones18/rjones18/assets/64709385/3a9ea3a0-5e08-4a32-bb03-4c9af8e5d42b" width="84" height="84" />
  <img alt="Microsoft Certified: Azure Developer Associate" title="Microsoft Certified: Azure Developer Associate" src="https://github.com/rjones18/rjones18/assets/64709385/49519f46-127d-4c1c-a8a0-bdb00a8cdec4" width="84" height="84" />
  <img alt="Microsoft Certified: Azure Security Engineer Associate" title="Microsoft Certified: Azure Security Engineer Associate" src="https://github.com/rjones18/rjones18/assets/64709385/6d731d33-2a3b-4435-959d-7a75ebcc3da7" width="84" height="84" />
  <img alt="Microsoft Certified: DevOps Engineer Expert" title="Microsoft Certified: DevOps Engineer Expert" src="https://github.com/rjones18/rjones18/assets/64709385/d21a3ce1-c5b3-4746-90f5-07d9374095b2" width="84" height="84" />
  <img alt="CompTIA Security+" title="CompTIA Security+" src="https://github.com/rjones18/rjones18/assets/64709385/e4eea197-1d30-4e5a-b5c7-244a789b1d6a" width="84" height="84" />
  <img alt="Certified Kubernetes Administrator (CKA)" title="Certified Kubernetes Administrator (CKA)" src="https://github.com/rjones18/rjones18/assets/64709385/8272c31e-fcde-4fba-b104-40fcbeb17512" width="84" height="84" />
</p>

---

## 🐍 Snake Way

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/rjones18/rjones18/output/snake-way-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/rjones18/rjones18/output/snake-way.svg">
    <img alt="Animation of a snake eating my GitHub contribution graph" src="https://raw.githubusercontent.com/rjones18/rjones18/output/snake-way.svg">
  </picture>
</p>
<p align="center"><sub>A year of contributions, one very long road. Regenerated daily.</sub></p>

---

<p align="center">
  🐉 <b>Thanks for stopping by.</b> Keep training: your power level is always rising.<br>
  <a href="https://www.linkedin.com/in/reginald-jones-297093124/">Let's connect</a>, especially if you're building secure-by-default cloud platforms.
</p>

<p align="center">
<!-- UPDATED:START -->
<sub>Self-updating sections refresh daily via GitHub Actions · last change December 13, 2026</sub>
<!-- UPDATED:END -->
</p>
