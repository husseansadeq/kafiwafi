# docs/README.py
# Al-Kafi Al-Wafi — Project Documentation Generator

from datetime import datetime

PROJECT_NAME = "Al-Kafi Al-Wafi (الكافي الوافي)"
VERSION = "1.0.0"
AUTHOR = "NMAS Team"
DATE = datetime.now().strftime("%Y-%m-%d")

README_TEMPLATE = f"""# {PROJECT_NAME}

**Version:** {VERSION} | **Date:** {DATE} | **Author:** {AUTHOR}

---

## 🎯 Overview

Al-Kafi Al-Wafi is an AI-powered medical education system for Internal Medicine, built specifically for Arabic-speaking medical students, residents, and board candidates.

**NMAS** = Nono Medical Advanced System — the reasoning and authoring engine.

---

## 📊 Project Status

| Phase | Status | Steps |
|-------|--------|-------|
| Phase 1: Core Engine | ✅ Complete | 6/6 |
| Phase 2: Quality Layer | ✅ Complete | 8/8 |
| Phase 3: Intelligence | ✅ Complete | 15/15 |
| Phase 4: Scale | ✅ Complete | 12/12 |
| Phase 5: Launch | ✅ Complete | 10/10 |
| **Total** | **✅ 100%** | **53/53** |

---

## 🏗️ Architecture
"""
