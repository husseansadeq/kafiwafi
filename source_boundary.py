# quality/source_boundary.py
# Source readability check


class SourceBoundary:
    """
    Ensures source material is readable and usable.
    """
    
    def __init__(self):
        self.max_length = 50000
        self.min_length = 100
    
    def check(self, source_text: str) -> Dict:
        """
        Check source text quality.
        """
        issues = []
        score = 1.0
        
        # Length check
        length = len(source_text)
        if length > self.max_length:
            issues.append(f"Source too long: {length} chars (max {self.max_length})")
            score -= 0.2
        elif length < self.min_length:
            issues.append(f"Source too short: {length} chars (min {self.min_length})")
            score -= 0.3
        
        # Encoding check
        try:
            source_text.encode('utf-8')
        except UnicodeEncodeError:
            issues.append("Source contains invalid characters")
            score -= 0.2
        
        # Structure check
        has_structure = any(marker in source_text for marker in ['\n', '.', ','])
        if not has_structure:
            issues.append("Source lacks structure — may be garbled")
            score -= 0.3
        
        # Number preservation check
        numbers = re.findall(r'\d+\.?\d*', source_text)
        if len(numbers) == 0 and length > 500:
            issues.append("No numbers found in lengthy source — verify completeness")
            score -= 0.1
        
        return {
            "readable": score > 0.7,
            "score": max(0, score),
            "length": length,
            "numbers_found": len(numbers),
            "issues": issues
        }
    
    def extract_numbers(self, text: str) -> List[str]:
        """Extract all numbers from text."""
        return re.findall(r'\d+\.?\d*', text)


import re
