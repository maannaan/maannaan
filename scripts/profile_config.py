"""
Single source of truth for everything personal in this profile README.

Generators import from here, so changing bio/stack/handle is a one-file edit.

Regenerate after editing:
  python scripts/fetch_contributions.py
  python scripts/fetch_ops_log.py
  python scripts/make_cage.py
"""

# ---- identity -------------------------------------------------------------
GITHUB_USER = "maannaan"
FULL_NAME = "Manan Paliwal"
TAGLINE = "DevOps & Cloud Platform Engineer · Kadel Labs"
ROLE_LINE = "Platform Engineer @ Kadel Labs"
LOCATION = "Udaipur, Rajasthan"
CERT_CHIP = "RHCSA 2025"

PROMPT_USER = "manan"
PROMPT_HOST = "ops"

# First year with contributions (heatmap scrape walks year-by-year from here).
ACCOUNT_START_YEAR = 2023

# ---- control room ---------------------------------------------------------
CLOUDS = [
    {"name": "AWS", "status": "healthy", "detail": "EKS · S3 · IAM"},
    {"name": "Azure", "status": "healthy", "detail": "AKS · DevOps"},
    {"name": "GCP", "status": "healthy", "detail": "GKE · Cloud Run"},
    {"name": "Proxmox", "status": "healthy", "detail": "On-prem · DR"},
]

PIPELINE_STAGES = [
    "commit",
    "build",
    "scan",
    "deploy",
    "observe",
]

FOCUS_TILES = [
    {
        "title": "Kubernetes Platform",
        "body": "Multi-tenant SaaS · Helm · GitOps",
    },
    {
        "title": "AI Infrastructure",
        "body": "WhisperX · Ollama · vLLM · MCP",
    },
    {
        "title": "Observability",
        "body": "Prometheus · Grafana · OTel · Datadog",
    },
]

# ---- cage-03 night shift --------------------------------------------------
# Load bars on the shift board. Width is relative, not a live CPU reading.
CAGE_SERVICES = [
    ("kube-apiserver", 0.88, "Kubernetes"),
    ("terraform", 0.74, "IaC"),
    ("otel-collector", 0.66, "Observability"),
    ("jenkins", 0.57, "CI"),
    ("whisperx", 0.48, "GPU"),
    ("ollama", 0.40, "Local LLM"),
]

# ---- stack matrix ---------------------------------------------------------
# Colored rail + short mark, drawn like a terminal stack card.
STACK = [
    {"name": "Kubernetes", "mark": "K8", "rail": "#326ce5"},
    {"name": "Terraform", "mark": "Tf", "rail": "#7b42bc"},
    {"name": "AWS", "mark": "AW", "rail": "#ff9900"},
    {"name": "Docker", "mark": "Dk", "rail": "#2496ed"},
    {"name": "Python", "mark": "Py", "rail": "#ffd43b"},
    {"name": "Go", "mark": "Go", "rail": "#00add8"},
    {"name": "Linux", "mark": "Lx", "rail": "#f0b429"},
    {"name": "Prometheus", "mark": "Pr", "rail": "#e6522c"},
    {"name": "Helm", "mark": "He", "rail": "#8b5cf6"},
    {"name": "Ansible", "mark": "An", "rail": "#ee0000"},
    {"name": "PostgreSQL", "mark": "Pg", "rail": "#336791"},
    {"name": "Jenkins", "mark": "Jk", "rail": "#d33833"},
    {"name": "GCP", "mark": "GC", "rail": "#34a853"},
    {"name": "Azure", "mark": "Az", "rail": "#0078d4"},
    {"name": "TypeScript", "mark": "Ts", "rail": "#3178c6"},
]

# ---- flagship projects ----------------------------------------------------
# href is set only when the repository is public.
FLAGSHIPS = [
    {
        "name": "Deplot",
        "blurb": "Reads a repo, deploys it, watches it, and heals it.",
        "href": "https://github.com/maannaan/Deplot",
    },
    {
        "name": "Continuum",
        "blurb": "Company memory that stays true over time.",
        "href": "",
    },
    {
        "name": "Chief",
        "blurb": "Local-first mission runner with an auditable agent workforce.",
        "href": "",
    },
    {
        "name": "Hive",
        "blurb": "Shared project context, with an answer that names its source.",
        "href": "",
    },
    {
        "name": "Ripple",
        "blurb": "Simulates a SKU change before it touches production.",
        "href": "https://github.com/maannaan/Ripple",
    },
]

# ---- open source, filled as the work lands --------------------------------
OSS_QUEUE = [
    {"target": "Kubernetes", "intent": "controllers and docs"},
    {"target": "OpenTelemetry", "intent": "collector and conventions"},
    {"target": "Terraform", "intent": "provider patches"},
]

# ---- mission dossiers -----------------------------------------------------
MISSIONS = [
    {
        "id": "D-001",
        "title": "Enterprise Kubernetes Platform",
        "outcome": "Multi-tenant SaaS platform across AWS, Azure, and GCP",
        "stack": "Helm · GitOps · Kafka · Prometheus",
    },
    {
        "id": "D-002",
        "title": "WhisperX AI Infrastructure",
        "outcome": "GPU transcription services with batch ETL at scale",
        "stack": "Docker · GPU · ETL · Linux",
    },
    {
        "id": "D-003",
        "title": "AI Agent & Local LLM Platform",
        "outcome": "Self-hosted multi-agent orchestration without external deps",
        "stack": "LangGraph · CrewAI · Ollama · Vault",
    },
]
