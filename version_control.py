# database/version_control.py
# Guideline versioning

from typing import Dict, List, Optional
from datetime import datetime, date


class GuidelineVersionControl:
    """
    Tracks versions of clinical guidelines.
    """
    
    def __init__(self):
        self.versions = {}
    
    def register_guideline(self, name: str, version: str,
                          effective_date: str, url: str = "",
                          notes: str = "") -> Dict:
        """
        Register a new guideline version.
        """
        guideline = {
            "name": name,
            "version": version,
            "effective_date": effective_date,
            "url": url,
            "notes": notes,
            "registered_at": datetime.now().isoformat(),
            "superseded_by": None,
            "active": True
        }
        
        # Deactivate previous version
        key = name.lower()
        if key in self.versions:
            self.versions[key]["active"] = False
            self.versions[key]["superseded_by"] = version
        
        self.versions[key] = guideline
        
        return guideline
    
    def get_active_guideline(self, name: str) -> Optional[Dict]:
        """Get currently active version of guideline."""
        return self.versions.get(name.lower())
    
    def check_freshness(self, name: str, max_age_days: int = 365) -> Dict:
        """
        Check if guideline is up to date.
        """
        guideline = self.get_active_guideline(name)
        
        if not guideline:
            return {
                "status": "unknown",
                "message": f"Guideline '{name}' not registered"
            }
        
        effective = datetime.strptime(guideline["effective_date"], "%Y-%m-%d")
        age_days = (datetime.now() - effective).days
        
        if age_days > max_age_days:
            return {
                "status": "stale",
                "age_days": age_days,
                "message": f"Guideline is {age_days} days old — check for updates"
            }
        
        return {
            "status": "fresh",
            "age_days": age_days,
            "message": "Guideline is current"
        }
    
    def list_all_guidelines(self) -> List[Dict]:
        """List all registered guidelines."""
        return list(self.versions.values())
    
    def compare_versions(self, name: str, old_version: str,
                         new_version: str) -> Dict:
        """
        Compare two versions of a guideline.
        """
        # In real implementation, would fetch and compare actual content
        return {
            "guideline": name,
            "old_version": old_version,
            "new_version": new_version,
            "major_changes": [],
            "minor_changes": [],
            "unchanged": []
        }


# Alias for backwards compatibility
GuidelineVersion = GuidelineVersionControl
