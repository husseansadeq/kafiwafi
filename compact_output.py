# quality/compact_output.py
# Two-line status display


class CompactOutput:
    """
    Generates compact two-line status display.
    """
    
    def __init__(self):
        self.status_icons = {
            "pass": "✅",
            "fail": "❌",
            "warning": "⚠️",
            "pending": "⏳",
            "running": "🔄"
        }
    
    def generate_status(self, chapter_status: Dict) -> str:
        """
        Generate two-line status.
        
        Line 1: Topic + Progress + Safety
        Line 2: Quality score + Issues
        """
        topic = chapter_status.get("topic", "Unknown")
        progress = chapter_status.get("progress", 0)
        safety = chapter_status.get("safety", "unknown")
        score = chapter_status.get("score", 0)
        issues = chapter_status.get("issues", [])
        
        # Line 1
        safety_icon = self.status_icons.get(safety, "⏳")
        line1 = f"{safety_icon} {topic} | {progress}% complete"
        
        # Line 2
        if score >= 0.9:
            score_icon = "🟢"
        elif score >= 0.7:
            score_icon = "🟡"
        else:
            score_icon = "🔴"
        
        issue_count = len(issues)
        issue_text = f"{issue_count} issues" if issue_count > 0 else "No issues"
        
        line2 = f"{score_icon} Quality: {score:.0%} | {issue_text}"
        
        return f"{line1}\n{line2}"
    
    def generate_mini_status(self, checks: Dict) -> str:
        """Generate ultra-compact status."""
        icons = []
        for check_name, result in checks.items():
            if result.get("passed"):
                icons.append("✓")
            else:
                icons.append("✗")
        
        return "".join(icons)
