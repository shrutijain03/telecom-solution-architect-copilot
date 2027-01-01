# -------------------- WEB-ONLY KNOWLEDGE SOURCES --------------------
# PDFs removed - knowledge comes entirely from URLs below.
# Groq is used ONLY for structuring/polishing answers, NOT as knowledge source.

PDF_SOURCES = {}   # Empty - no PDFs
ENABLE_PDF  = True
ENABLE_WEB  = True

WEB_SOURCES = [

    # ── eTOM / Business Process Framework ──────────────────────────────
    "https://www.tmforum.org/business-process-framework/",

    # ── SID / Information Framework ────────────────────────────────────
    "https://www.tmforum.org/information-framework-sid/",

    # ── TM Forum Open APIs ──────────────────────────────────────────────
    "https://www.tmforum.org/oda/open-apis/",

    # ── TM Forum ODA (Open Digital Architecture) ───────────────────────
    "https://www.tmforum.org/oda/",
    "https://www.tmforum.org/oda/oda-canvas/",

    # ── OSS/BSS Architecture ────────────────────────────────────────────

    # --- ServiceNow Telecom Documentation ---
"https://www.servicenow.com/docs/r/telecom-network-inventory/telecommunications-network-inventory/telecom-network-inventory.html",

"https://www.servicenow.com/docs/r/telecom-network-inventory/telecommunications-network-inventory/exploring-telecommunicatons-network-inventory.html",

"https://www.servicenow.com/docs/r/telecom-network-inventory/telecommunications-network-inventory/uses-for-network-inventory-data.html",

"https://www.servicenow.com/docs/r/telecom-service-ops/telecommunications-service-operations-management/tsom-visibility.html",
]

import os
from dotenv import load_dotenv

load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")

if not PINECONE_API_KEY:
    raise ValueError("PINECONE_API_KEY is not configured")

PINECONE_INDEX_NAME = "telecom-solution-architect-copilot"