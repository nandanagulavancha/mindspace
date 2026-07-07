import re

class TextCleaner:
    
    def _clean_headers_footers(self, text: str) -> str:
        lines = text.split('\n')
        filtered = []
        for line in lines:
            stripped = line.strip()

            if not stripped:
                filtered.append(line)
                continue

            is_header_footer = len(stripped) < 30 and (
                stripped.isupper() or 
                re.match(r'^(chapter|section|page|vol\b|part)\b', stripped, re.IGNORECASE)
            )
            
            if is_header_footer:
                continue
            filtered.append(line)
        return "\n".join(filtered)
    
    def _remove_page_numbers(self, text: str) -> str:
        return re.sub(r'(?m)^\s*\d+\s*$\n?', '', text)
    
    def _remove_white_space(self, text: str) -> str:
        text = re.sub(r'[ \t]+', ' ', text)  # Collapse spaces/tabs only
        text = re.sub(r'\n{3,}', '\n\n', text)  # Limit massive gaps to a standard double newline
        return text.strip()
        
    def _fix_hyphenation(self, text: str) -> str:
        return re.sub(r'[-–—]\r?\n', '', text)
    
    def clean(self, text : str):
        text = self._clean_headers_footers(text)
        text = self._remove_white_space(text)
        text = self._remove_page_numbers(text)
        text = self._fix_hyphenation(text)
        return text
