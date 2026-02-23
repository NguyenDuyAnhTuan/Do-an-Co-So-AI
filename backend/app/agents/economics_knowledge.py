"""
Economics Knowledge Base - Domain-specific templates and knowledge
"""
from typing import Dict, List
from enum import Enum

class EconomicsTopicCategory(Enum):
    """Categories of Economics topics"""
    MICROECONOMICS = "microeconomics"
    MACROECONOMICS = "macroeconomics"
    FINANCE = "finance"
    MARKETING = "marketing"
    BUSINESS = "business"
    ECONOMETRICS = "econometrics"
    DEVELOPMENT = "development"
    INTERNATIONAL = "international"

# Domain-specific slide templates
ECONOMICS_TEMPLATES = {
    "microeconomics": {
        "key_concepts": [
            "Cung và Cầu (Supply & Demand)",
            "Độ co giãn (Elasticity)",
            "Cân bằng thị trường (Market Equilibrium)",
            "Chi phí sản xuất (Production Costs)",
            "Cấu trúc thị trường (Market Structures)"
        ],
        "common_formulas": {
            "elasticity": "E_d = \\frac{\\% \\Delta Q_d}{\\% \\Delta P}",
            "marginal_cost": "MC = \\frac{\\Delta TC}{\\Delta Q}",
            "profit_max": "MR = MC"
        }
    },
    "macroeconomics": {
        "key_concepts": [
            "GDP và tăng trưởng kinh tế",
            "Lạm phát và thất nghiệp",
            "Chính sách tiền tệ",
            "Chính sách tài khóa",
            "Cán cân thanh toán"
        ],
        "common_formulas": {
            "gdp": "GDP = C + I + G + (X - M)",
            "multiplier": "k = \\frac{1}{1 - MPC}",
            "inflation": "\\pi = \\frac{P_t - P_{t-1}}{P_{t-1}} \\times 100\\%"
        }
    },
    "finance": {
        "key_concepts": [
            "Giá trị thời gian của tiền (Time Value)",
            "Rủi ro và lợi nhuận (Risk & Return)",
            "Định giá tài sản (Asset Valuation)",
            "Danh mục đầu tư (Portfolio Theory)",
            "Cấu trúc vốn (Capital Structure)"
        ],
        "common_formulas": {
            "npv": "NPV = \\sum_{t=0}^{n} \\frac{CF_t}{(1+r)^t}",
            "capm": "E(R_i) = R_f + \\beta_i[E(R_m) - R_f]",
            "wacc": "WACC = w_d r_d (1-T) + w_e r_e"
        }
    },
    "marketing": {
        "key_concepts": [
            "4P Marketing Mix",
            "Phân khúc thị trường (Segmentation)",
            "Hành vi người tiêu dùng",
            "Chiến lược thương hiệu",
            "Marketing số (Digital Marketing)"
        ],
        "frameworks": [
            "SWOT Analysis",
            "Porter's Five Forces",
            "BCG Matrix",
            "AIDA Model"
        ]
    }
}

# Slide structure templates by topic type
SLIDE_STRUCTURE_TEMPLATES = {
    "concept_definition": {
        "structure": [
            "Định nghĩa chính thức",
            "Giải thích bằng ngôn ngữ đơn giản",
            "Các yếu tố cấu thành",
            "Ví dụ minh họa",
            "Ý nghĩa/Tầm quan trọng"
        ]
    },
    "theory_explanation": {
        "structure": [
            "Bối cảnh lý thuyết",
            "Các giả định cơ bản",
            "Mô hình/Công thức",
            "Phân tích ứng dụng",
            "Hạn chế của lý thuyết"
        ]
    },
    "data_analysis": {
        "structure": [
            "Nguồn dữ liệu",
            "Xu hướng chính",
            "So sánh/Phân tích",
            "Nhận xét và giải thích",
            "Hàm ý chính sách"
        ]
    },
    "case_study": {
        "structure": [
            "Bối cảnh tình huống",
            "Vấn đề chính",
            "Phân tích nguyên nhân",
            "Giải pháp áp dụng",
            "Bài học rút ra"
        ]
    }
}

# Common LaTeX packages for Economics
ECONOMICS_LATEX_PACKAGES = """
\\usepackage{amsmath}       % Mathematical formulas
\\usepackage{amssymb}       % Mathematical symbols
\\usepackage{booktabs}      % Professional tables
\\usepackage{graphicx}      % Include graphics
\\usepackage{tikz}          % Diagrams and graphs
\\usetikzlibrary{shapes,arrows,positioning}
\\usepackage{pgfplots}      % Economic graphs
\\pgfplotsset{compat=1.18}
"""

# LaTeX snippets for common economic diagrams
ECONOMICS_DIAGRAMS = {
    "supply_demand": """
% Supply and Demand Curve
\\begin{tikzpicture}[scale=0.7]
  \\draw[->] (0,0) -- (6,0) node[right] {Q};
  \\draw[->] (0,0) -- (0,6) node[above] {P};
  \\draw[red, thick] (1,5) -- (5,1) node[right] {D};
  \\draw[blue, thick] (1,1) -- (5,5) node[right] {S};
  \\draw[dashed] (3,3) -- (3,0) node[below] {$Q^*$};
  \\draw[dashed] (3,3) -- (0,3) node[left] {$P^*$};
  \\fill (3,3) circle (2pt) node[above right] {E};
\\end{tikzpicture}
""",
    "production_function": """
% Production Function
\\begin{tikzpicture}[scale=0.7]
  \\draw[->] (0,0) -- (6,0) node[right] {L};
  \\draw[->] (0,0) -- (0,5) node[above] {Q};
  \\draw[thick, domain=0:5.5] plot (\\x, {2*sqrt(\\x)});
  \\node at (5,4) {$Q = f(L,K)$};
\\end{tikzpicture}
"""
}

class EconomicsKnowledgeBase:
    """Knowledge base for Economics domain"""
    
    @staticmethod
    def get_topic_category(topic: str) -> str:
        """Detect topic category from topic string"""
        topic_lower = topic.lower()
        
        keywords_map = {
            EconomicsTopicCategory.MICROECONOMICS: ["cung", "cầu", "thị trường", "độ co giãn", "cạnh tranh"],
            EconomicsTopicCategory.MACROECONOMICS: ["gdp", "lạm phát", "thất nghiệp", "tiền tệ", "tài khóa"],
            EconomicsTopicCategory.FINANCE: ["đầu tư", "tài chính", "chứng khoán", "trái phiếu", "rủi ro"],
            EconomicsTopicCategory.MARKETING: ["marketing", "quảng cáo", "thương hiệu", "4p", "khách hàng"],
            EconomicsTopicCategory.BUSINESS: ["kinh doanh", "quản trị", "chiến lược", "mô hình"],
        }
        
        for category, keywords in keywords_map.items():
            if any(kw in topic_lower for kw in keywords):
                return category.value
        
        return "general"
    
    @staticmethod
    def get_recommended_concepts(category: str) -> List[str]:
        """Get recommended concepts for a category"""
        return ECONOMICS_TEMPLATES.get(category, {}).get("key_concepts", [])
    
    @staticmethod
    def get_relevant_formulas(category: str) -> Dict[str, str]:
        """Get relevant formulas for a category"""
        return ECONOMICS_TEMPLATES.get(category, {}).get("common_formulas", {})
    
    @staticmethod
    def get_slide_structure(slide_type: str) -> List[str]:
        """Get recommended structure for a slide type"""
        return SLIDE_STRUCTURE_TEMPLATES.get(slide_type, {}).get("structure", [])
    
    @staticmethod
    def enhance_prompt_with_domain_knowledge(topic: str, level: str) -> str:
        """Enhance prompt with domain-specific knowledge"""
        category = EconomicsKnowledgeBase.get_topic_category(topic)
        concepts = EconomicsKnowledgeBase.get_recommended_concepts(category)
        formulas = EconomicsKnowledgeBase.get_relevant_formulas(category)
        
        enhancement = f"\n\nKIẾN THỨC CHUYÊN NGÀNH:\n"
        
        if concepts:
            enhancement += f"Khái niệm liên quan: {', '.join(concepts[:3])}\n"
        
        if formulas:
            enhancement += f"Công thức phổ biến: {', '.join(formulas.keys()[:2])}\n"
        
        return enhancement

# Singleton instance
economics_kb = EconomicsKnowledgeBase()
