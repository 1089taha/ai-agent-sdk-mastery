# tools/tools.py - FIXED VERSION

from agents import function_tool
import logging

# Set up logging
logger = logging.getLogger(__name__)

# Simulated order database
ORDERS_DB = {
    "ORD001": {"status": "shipped", "tracking": "TRK123456", "eta": "2 days"},
    "ORD002": {"status": "processing", "tracking": None, "eta": "3-5 days"},
    "ORD003": {"status": "delivered", "tracking": "TRK789012", "eta": "delivered"},
    "ORD004": {"status": "cancelled", "tracking": None, "eta": None}
}

# FAQ database - FIXED STRUCTURE
FAQ_DB = {
    "brand_name": "Our brand name is Soan Suture - a traditional clothing brand from Multan, Pakistan.",
    "specialization": "We specialize in traditional and cultural artistry unique to the Multan region. We create bright, colorful suits with block prints, mirrored work (sheesha), and vibrant embroidery. We offer both men's and women's clothing, especially the iconic Multani ajrak prints.",
    "contact": "You can contact us via email at support@soansuture.com, phone at +92-61-7890-1234, or visit us at Main Qasim Road, Multan, Pakistan.",
    "based_in": "We are based in Multan, Pakistan. This city is known for its distinctive blue pottery, intricate embroidery, and rich cultural heritage, all of which influence our brand's aesthetics.",
    "return_policy": "You can return items within 30 days of purchase with original receipt. Items must be in original condition.",
    "refund": "Refunds are processed within 5-7 business days after we receive your returned item.",
    "shipping": "We offer standard shipping (5-7 days) for $5.99 and express shipping (2-3 days) for $12.99.",
    "delivery": "Standard delivery takes 5-7 business days, express delivery takes 2-3 business days.",
    "warranty": "All products come with a 1-year manufacturer warranty covering defects.",
    "payment": "We accept all major credit cards, PayPal, Apple Pay, and bank transfers.",
    "support": "Our customer support is available Monday-Friday, 9AM-6PM EST via chat, email, or phone.",
    "exchange": "You can exchange items within 30 days. Size exchanges are free, other exchanges may have a $5 fee."
}

def order_not_found_error(error, order_id):
    """Handle when order is not found"""
    logger.error(f"Order lookup failed: {error}")
    return f"I couldn't find order {order_id}. Please check your order ID or contact support for assistance."

@function_tool(
    name_override="get_order_status",
    description_override="Look up customer order status, tracking, and delivery information by order ID",
    failure_error_function=order_not_found_error
)
def get_order_status(order_id: str):
    """Get order status information"""
    logger.info(f"Looking up order: {order_id}")
    
    order_id = order_id.upper().strip()
    
    if order_id in ORDERS_DB:
        order_info = ORDERS_DB[order_id]
        
        result = {
            "order_id": order_id,
            "status": order_info["status"],
            "estimated_delivery": order_info["eta"]
        }
        
        if order_info["tracking"]:
            result["tracking_number"] = order_info["tracking"]
        
        return result
    else:
        raise ValueError(f"Order {order_id} not found in system")

@function_tool(
    name_override="get_company_info",
    description_override="Get information about Soan Suture company including brand name, specialization, contact details, location, policies, and services"
)
def get_company_info(query: str):
    """
    Get company information based on user query
    
    Args:
        query: What the customer wants to know about the company
    
    Returns:
        Relevant company information
    """
    logger.info(f"Company info lookup for: {query}")
    
    query_lower = query.lower().strip()
    
    # Direct keyword mapping
    keyword_matches = {
        "brand_name": ["brand", "name", "company name", "what's your name", "who are you"],
        "specialization": ["specialization", "specialize", "products", "what do you sell", "focus", "clothing"],
        "contact": ["contact", "email", "phone", "address", "reach you"],
        "based_in": ["based", "location", "where", "city", "from"],
        "return_policy": ["return", "refund", "give back"],
        "shipping": ["shipping", "delivery", "deliver", "send"],
        "payment": ["payment", "pay", "card", "paypal"],
        "warranty": ["warranty", "defect", "guarantee"],
        "support": ["support", "help", "hours"],
        "exchange": ["exchange", "change size"]
    }
    
    # Find matching category
    for category, keywords in keyword_matches.items():
        if any(keyword in query_lower for keyword in keywords):
            if category in FAQ_DB:
                return FAQ_DB[category]
    
    # If no specific match, return general info
    return "I can provide information about our brand name, specialization, contact details, return policy, shipping, payment methods, warranty, and support hours. What would you like to know?"



