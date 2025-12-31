"""
Aesthetic Explanation Engine
Provides historical context and cultural signals for each aesthetic
"""

from typing import Dict, List


class AestheticExplanation:
    """
    Provides detailed explanations, historical context, and cultural signals
    for each aesthetic in the taxonomy.
    """
    
    AESTHETIC_DATABASE = {
        "Y2K Revival": {
            "explanation": "A resurgence of early-2000s fashion characterized by low-rise jeans, tiny tops, metallic fabrics, and butterfly motifs. Combines nostalgia with contemporary sensibilities.",
            "historical_context": "Originated in the late 1990s to early 2000s, influenced by pop stars like Britney Spears and Christina Aguilera. The revival began around 2019-2020, driven by Gen Z's fascination with pre-social media fashion.",
            "cultural_signals": [
                "Playful, optimistic energy",
                "Nostalgia for pre-9/11 era",
                "Rejection of minimalist 2010s",
                "Body positivity through revealing silhouettes"
            ]
        },
        "Gorpcore": {
            "explanation": "Fashion aesthetic centered around outdoor and technical gear worn in urban settings. 'GORP' stands for 'Good Ol' Raisins and Peanuts' (trail mix), referencing hiking culture.",
            "historical_context": "Emerged in the mid-2010s, popularized by brands like Arc'teryx, Patagonia, and Salomon. Represents a shift from performance-only gear to fashion statement.",
            "cultural_signals": [
                "Practicality over formality",
                "Connection to nature and outdoor activities",
                "Anti-fashion stance",
                "Sustainability consciousness"
            ]
        },
        "Cyber-Fairy": {
            "explanation": "A hybrid aesthetic combining futuristic digital elements with ethereal, fantasy-inspired details. Think holographic fabrics, platform boots, and pastel cyberpunk.",
            "historical_context": "Emerged in the late 2010s, influenced by anime, K-pop, and internet subcultures. Represents a fusion of technology and escapism.",
            "cultural_signals": [
                "Digital native identity",
                "Escapism and fantasy",
                "Gender fluidity",
                "Online community belonging"
            ]
        },
        "Dark Academia": {
            "explanation": "A romanticized academic aesthetic inspired by classic literature, vintage tweed, and scholarly pursuits. Dark, moody color palettes with intellectual undertones.",
            "historical_context": "Gained popularity on Tumblr and TikTok around 2019-2020. Draws from 1940s-1960s academic fashion and Gothic literature.",
            "cultural_signals": [
                "Intellectual aspiration",
                "Nostalgia for traditional education",
                "Literary and artistic appreciation",
                "Anti-mainstream elitism"
            ]
        },
        "Cottagecore": {
            "explanation": "An aesthetic idealizing rural life, nature, and traditional crafts. Features floral prints, natural fabrics, and pastoral imagery.",
            "historical_context": "Became prominent during the COVID-19 pandemic (2020-2021) as people sought comfort and escape from urban life.",
            "cultural_signals": [
                "Desire for simplicity",
                "Environmental consciousness",
                "Feminine romanticism",
                "Rejection of fast fashion"
            ]
        },
        "Minimalist": {
            "explanation": "Clean, simple silhouettes with neutral colors and high-quality basics. Emphasizes quality over quantity and timeless pieces.",
            "historical_context": "Rooted in 1990s minimalism (Calvin Klein, Jil Sander) and Japanese design philosophy. Experienced a major revival in the 2010s.",
            "cultural_signals": [
                "Anti-consumerism",
                "Quality over quantity",
                "Professional sophistication",
                "Sustainability through longevity"
            ]
        },
        "Streetwear": {
            "explanation": "Casual clothing influenced by skateboarding, hip-hop, and youth culture. Characterized by graphic tees, sneakers, and logo-driven designs.",
            "historical_context": "Originated in 1980s-1990s California skate culture and New York hip-hop. Evolved into luxury fashion in the 2010s.",
            "cultural_signals": [
                "Youth culture identity",
                "Casual comfort",
                "Brand consciousness",
                "Subcultural belonging"
            ]
        },
        "Vintage": {
            "explanation": "Fashion inspired by past decades, typically 20th century. Can reference specific eras (60s mod, 70s disco, 80s power dressing).",
            "historical_context": "Vintage fashion has been cyclical throughout history. Current revival emphasizes sustainability and unique personal style.",
            "cultural_signals": [
                "Sustainability through reuse",
                "Individuality and uniqueness",
                "Historical appreciation",
                "Anti-fast fashion"
            ]
        },
        "Techwear": {
            "explanation": "Futuristic, functional clothing with technical fabrics, modular designs, and cyberpunk aesthetics. Emphasizes performance and innovation.",
            "historical_context": "Emerged in the 2010s, influenced by science fiction, military gear, and performance sportswear. Popularized by brands like Acronym and Nike ACG.",
            "cultural_signals": [
                "Futurism and innovation",
                "Performance and utility",
                "Tech-savvy identity",
                "Urban survivalism"
            ]
        },
        "Normcore": {
            "explanation": "Deliberately unremarkable, average-looking clothing. Rejects fashion trends in favor of generic, comfortable basics.",
            "historical_context": "Coined in 2014 by trend forecasting group K-Hole. Represents a reaction against conspicuous consumption and trend-chasing.",
            "cultural_signals": [
                "Anti-fashion statement",
                "Comfort and practicality",
                "Rejection of status symbols",
                "Irony and self-awareness"
            ]
        },
        "Grunge": {
            "explanation": "Anti-fashion aesthetic characterized by flannel shirts, ripped jeans, and unkempt appearance. Originated in 1990s Seattle music scene.",
            "historical_context": "Emerged from the Pacific Northwest music scene in the late 1980s-early 1990s. Popularized by bands like Nirvana and Pearl Jam.",
            "cultural_signals": [
                "Anti-establishment",
                "Authenticity over polish",
                "Musical subculture",
                "Rejection of consumerism"
            ]
        },
        "Preppy": {
            "explanation": "Classic, conservative style inspired by Ivy League and country club fashion. Features polo shirts, khakis, and traditional patterns.",
            "historical_context": "Rooted in 1950s-1960s American East Coast elite culture. Popularized by brands like Ralph Lauren and J.Crew.",
            "cultural_signals": [
                "Social status and privilege",
                "Tradition and conservatism",
                "Quality and heritage",
                "Professional readiness"
            ]
        },
        "Bohemian": {
            "explanation": "Free-spirited, artistic style with flowing fabrics, ethnic patterns, and layered accessories. Emphasizes creativity and nonconformity.",
            "historical_context": "Traces back to 19th century French bohemian artists. Revived in 1960s-1970s counterculture and continues to influence fashion.",
            "cultural_signals": [
                "Artistic and creative identity",
                "Freedom and nonconformity",
                "Cultural appreciation",
                "Natural and organic materials"
            ]
        },
        "Athleisure": {
            "explanation": "Athletic clothing worn in non-athletic contexts. Combines comfort and performance with everyday style.",
            "historical_context": "Became mainstream in the 2010s, driven by brands like Lululemon and the rise of wellness culture.",
            "cultural_signals": [
                "Health and wellness focus",
                "Comfort and practicality",
                "Active lifestyle",
                "Work-life balance"
            ]
        },
        "Goth": {
            "explanation": "Dark, dramatic aesthetic with black clothing, Victorian influences, and subcultural symbols. Emphasizes individuality and nonconformity.",
            "historical_context": "Emerged from 1980s post-punk music scene. Evolved into multiple subgenres (cybergoth, romantic goth, etc.).",
            "cultural_signals": [
                "Nonconformity and rebellion",
                "Artistic and literary interests",
                "Subcultural identity",
                "Rejection of mainstream beauty standards"
            ]
        }
    }
    
    def __init__(self):
        """Initialize explanation engine"""
        pass
    
    def get_explanation(self, aesthetic_name: str) -> Dict:
        """
        Get detailed explanation for an aesthetic.
        
        Args:
            aesthetic_name: Name of the aesthetic
            
        Returns:
            Dictionary with explanation, historical_context, and cultural_signals
        """
        if aesthetic_name not in self.AESTHETIC_DATABASE:
            raise KeyError(f"Aesthetic '{aesthetic_name}' not found in database")
        
        return self.AESTHETIC_DATABASE[aesthetic_name].copy()
    
    def list_all_aesthetics(self) -> List[Dict]:
        """List all available aesthetics with basic info"""
        return [
            {
                "name": name,
                "explanation": data["explanation"][:100] + "..." if len(data["explanation"]) > 100 else data["explanation"]
            }
            for name, data in self.AESTHETIC_DATABASE.items()
        ]

