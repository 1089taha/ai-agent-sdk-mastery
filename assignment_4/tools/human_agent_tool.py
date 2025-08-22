from agents import function_tool
import logging
from data.business_data import BUSINESS_DATA
from datetime import datetime, timedelta

# Set up logging
logger = logging.getLogger(__name__)

# ==========================================
# FUNCTION TOOL 1: GET BUSINESS INFORMATION
# ==========================================

def business_info_error_handler(error, business_type):
    """Handle when business type is not found"""
    logger.error(f"Business info lookup failed: {error}")
    available_types = ", ".join(BUSINESS_DATA.keys())
    return f"I don't have information about '{business_type}'. Available business types: {available_types}"

@function_tool(
    name_override="get_business_information",
    description_override="Get detailed information about business partnerships, wholesale, support cases, and other business opportunities",
    failure_error_function=business_info_error_handler
)
def get_business_info(business_type: str):
    """
    Get comprehensive business information
    
    Args:
        business_type: Type of business inquiry (e.g., 'wholesale', 'influencer_partnership', 'payment_issues')
    
    Returns:
        Detailed business information including requirements, benefits, and contact details
    """
    
    logger.info(f"Business info requested for: {business_type}")
    
    # Clean and normalize the business type
    business_type = business_type.lower().strip().replace(" ", "_")
    
    if business_type in BUSINESS_DATA:
        info = BUSINESS_DATA[business_type]
        
        # Format the response nicely
        response = {
            "business_type": business_type,
            "category": info.get("category", "Unknown"),
            "description": info.get("description", ""),
            "requirements": info.get("requirements", []),
            "benefits": info.get("benefits", []),
            "minimum_order": info.get("minimum_order", "Not specified"),
            "contact": info.get("contact", "support@soansuture.com"),
        }
        
        # Add specific fields based on category
        if info.get("category") == "Partnership":
            response["process"] = info.get("process", "Contact us for details")
            
        elif info.get("category") == "Customer Support":
            response["common_cases"] = info.get("common_cases", [])
            response["sla"] = info.get("sla", "Standard response time")
            response["required_info"] = info.get("required_info", [])
            
        elif info.get("category") == "Bulk Sales":
            response["pricing_tiers"] = info.get("pricing_tiers", {})
            
        return response
    else:
        raise ValueError(f"Business type '{business_type}' not found")

# ==========================================
# FUNCTION TOOL 2: CHECK ELIGIBILITY 
# ==========================================

@function_tool(
    name_override="check_business_eligibility", 
    description_override="Check if a customer meets the requirements for specific business partnerships or services"
)
def check_eligibility(business_type: str, customer_info: str):
    """
    Check if customer meets requirements for business opportunity
    
    Args:
        business_type: Type of business (e.g., 'influencer_partnership', 'wholesale')
        customer_info: Customer's background information (followers, business size, etc.)
    
    Returns:
        Eligibility assessment with recommendations
    """
    
    logger.info(f"Eligibility check for {business_type}: {customer_info}")
    
    business_type = business_type.lower().strip().replace(" ", "_")
    
    if business_type not in BUSINESS_DATA:
        return f"Cannot check eligibility for unknown business type: {business_type}"
    
    requirements = BUSINESS_DATA[business_type].get("requirements", [])
    
    # Simple keyword-based eligibility check (in real world, this would be more sophisticated)
    customer_lower = customer_info.lower()
    
    meets_requirements = []
    missing_requirements = []
    
    for req in requirements:
        req_lower = req.lower()
        
        # Check for common keywords in requirements
        if any(keyword in customer_lower for keyword in req_lower.split()):
            meets_requirements.append(req)
        else:
            missing_requirements.append(req)
    
    eligibility_score = len(meets_requirements) / len(requirements) * 100 if requirements else 100
    
    result = {
        "business_type": business_type,
        "eligibility_score": f"{eligibility_score:.0f}%",
        "status": "Eligible" if eligibility_score >= 70 else "Needs Review" if eligibility_score >= 40 else "Not Eligible",
        "meets_requirements": meets_requirements,
        "missing_requirements": missing_requirements,
        "next_steps": []
    }
    
    # Provide next steps based on eligibility
    if eligibility_score >= 70:
        result["next_steps"] = [
            f"Contact {BUSINESS_DATA[business_type].get('contact', 'support@soansuture.com')}",
            "Prepare required documentation",
            "Schedule a consultation call"
        ]
    elif eligibility_score >= 40:
        result["next_steps"] = [
            "Address missing requirements",
            "Build up your qualifications", 
            "Reapply in 3-6 months"
        ]
    else:
        result["next_steps"] = [
            "Focus on meeting basic requirements first",
            "Consider alternative business opportunities",
            "Contact us for guidance on qualification path"
        ]
    
    return result

# ==========================================
# FUNCTION TOOL 3: SCHEDULE CONSULTATION
# ==========================================

@function_tool(
    name_override="schedule_business_consultation",
    description_override="Schedule consultation calls or meetings for business partnerships and complex support cases"
)
def schedule_consultation(business_type: str, customer_contact: str, preferred_time: str = ""):
    """
    Schedule business consultation or meeting
    
    Args:
        business_type: Type of business inquiry
        customer_contact: Customer's contact information (email/phone)
        preferred_time: Customer's preferred time/date
        
    Returns:
        Consultation scheduling information
    """
    
    logger.info(f"Consultation requested for {business_type} by {customer_contact}")
    
    business_type = business_type.lower().strip().replace(" ", "_")
    
    if business_type not in BUSINESS_DATA:
        return f"Cannot schedule consultation for unknown business type: {business_type}"
    
    # Generate available time slots (next 7 days, business hours)
    available_slots = []
    for i in range(1, 8):  # Next 7 days
        date = datetime.now() + timedelta(days=i)
        if date.weekday() < 5:  # Monday to Friday
            available_slots.extend([
                f"{date.strftime('%Y-%m-%d')} 10:00 AM",
                f"{date.strftime('%Y-%m-%d')} 2:00 PM", 
                f"{date.strftime('%Y-%m-%d')} 4:00 PM"
            ])
    
    contact_person = BUSINESS_DATA[business_type].get("contact", "support@soansuture.com")
    
    result = {
        "business_type": business_type,
        "consultation_type": BUSINESS_DATA[business_type].get("category", "Business Discussion"),
        "customer_contact": customer_contact,
        "preferred_time": preferred_time if preferred_time else "Not specified",
        "available_slots": available_slots[:9],  # Show next 9 available slots
        "contact_person": contact_person,
        "meeting_format": "Phone call or video conference",
        "preparation_needed": [
            "Prepare your business background information",
            "List specific questions or requirements",
            "Have relevant documents ready for review"
        ],
        "next_steps": [
            f"Our team will contact you at {customer_contact} within 24 hours",
            "We'll confirm your preferred time slot",
            "You'll receive meeting details via email"
        ]
    }
    
    # Add specific preparation based on business type
    if "partnership" in business_type:
        result["preparation_needed"].extend([
            "Portfolio or business credentials",
            "Expected volume/commitment details"
        ])
    elif "support" in business_type or "issues" in business_type:
        result["preparation_needed"].extend([
            "Order details and issue documentation",
            "Screenshots or photos if applicable"
        ])
    
    return result

# ==========================================
# FUNCTION TOOL 4: GET SPECIALIZED CONTACT
# ==========================================

@function_tool(
    name_override="get_specialized_contact",
    description_override="Get specific contact information for different business departments and specialized services"
)
def get_contact_info(inquiry_type: str):
    """
    Get appropriate contact person/department for specific inquiries
    
    Args:
        inquiry_type: Type of inquiry (business_type or general category)
        
    Returns:
        Contact information with department details
    """
    
    logger.info(f"Contact info requested for: {inquiry_type}")
    
    inquiry_lower = inquiry_type.lower().strip().replace(" ", "_")
    
    # Direct business type lookup
    if inquiry_lower in BUSINESS_DATA:
        business_info = BUSINESS_DATA[inquiry_lower]
        return {
            "inquiry_type": inquiry_type,
            "primary_contact": business_info.get("contact", "support@soansuture.com"),
            "department": business_info.get("category", "General"),
            "response_time": business_info.get("sla", "24-48 hours"),
            "best_contact_method": "Email first, followed by phone call if urgent"
        }
    
    # Keyword-based contact routing
    contact_routing = {
        "partnership": "partnerships@soansuture.com",
        "wholesale": "wholesale@soansuture.com", 
        "influencer": "influencer@soansuture.com",
        "franchise": "franchise@soansuture.com",
        "payment": "payments@soansuture.com",
        "delivery": "logistics@soansuture.com",
        "quality": "quality@soansuture.com",
        "legal": "legal@soansuture.com",
        "export": "export@soansuture.com",
        "manufacturing": "manufacturing@soansuture.com"
    }
    
    for keyword, contact in contact_routing.items():
        if keyword in inquiry_lower:
            return {
                "inquiry_type": inquiry_type,
                "primary_contact": contact,
                "department": keyword.title(),
                "response_time": "24-48 hours",
                "backup_contact": "support@soansuture.com"
            }
    
    # Default contact
    return {
        "inquiry_type": inquiry_type,
        "primary_contact": "support@soansuture.com",
        "department": "General Support",
        "response_time": "24-48 hours",
        "note": "Our general support team will route your inquiry to the appropriate specialist"
    }


# ==========================================
# MY DESIGN THINKING PROCESS
# ==========================================

"""
WHY I DESIGNED THESE 4 FUNCTIONS:

1. GET_BUSINESS_INFO: 
   - Covers 80% of human agent queries ("tell me about...")
   - Returns structured data that's easy for agent to present
   - Handles both partnerships AND support cases

2. CHECK_ELIGIBILITY:
   - Saves time by pre-qualifying customers  
   - Gives clear next steps instead of just "yes/no"
   - Uses simple keyword matching (can be upgraded to AI later)

3. SCHEDULE_CONSULTATION: 
   - Converts interest into concrete next steps
   - Provides real available time slots
   - Sets proper expectations for preparation

4. GET_CONTACT_INFO:
   - Routes customers to right department quickly
   - Fallback to general support if no match
   - Prevents emails going to wrong person

DESIGN PRINCIPLES I FOLLOWED:
✅ Each function has single responsibility
✅ Clear error handling with helpful messages  
✅ Consistent return structure (dictionaries)
✅ Logging for debugging and monitoring
✅ Flexible input handling (handles variations)
✅ Actionable outputs (next steps, not just info)
"""