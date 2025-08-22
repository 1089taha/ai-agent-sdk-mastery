# Business Data Structure - Step by Step Design Process

BUSINESS_DATA = {
    
    # INFLUENCER PARTNERSHIPS
    "influencer_partnership": {
        "category": "Partnership",
        "description": "Collaborate with Soan Suture to showcase our traditional Pakistani clothing to your audience",
        "requirements": [
            "Minimum 500K subscribers/followers",
            "Fashion or lifestyle content focus",
            "Authentic engagement rate above 3%",
            "Professional content quality",
            "Based in Pakistan, India, or UAE preferred"
        ],
        "benefits": [
            "Free clothing items for content creation",
            "15% commission on sales from your referral code",
            "Early access to new collections",
            "Featured on our official social media",
            "Long-term partnership opportunities"
        ],
        "minimum_order": "No minimum - we provide products for content",
        "contact": "influencer@soansuture.com",
        "process": "Submit portfolio → Review (5-7 days) → Partnership agreement → Product selection"
    },

    # DROPSHIPPING PARTNERSHIP  
    "dropshipping": {
        "category": "Partnership",
        "description": "Sell Soan Suture products without inventory - we handle storage, packaging, and direct shipping to your customers",
        "requirements": [
            "Established e-commerce store or platform",
            "Minimum 1 year business experience",
            "Valid business registration",
            "Professional website/storefront",
            "Customer service capabilities"
        ],
        "benefits": [
            "20-35% profit margin on each sale",
            "No inventory investment required",
            "We handle all packaging and shipping",
            "Product photos and descriptions provided",
            "Dedicated dropship support team",
            "Real-time inventory updates"
        ],
        "minimum_order": "No minimum order - pay per sale",
        "contact": "dropship@soansuture.com",
        "process": "Application → Verification → Agreement → Platform integration → Start selling"
    },

    # WHOLESALE BUSINESS
    "wholesale": {
        "category": "Bulk Sales",
        "description": "Purchase Soan Suture products in bulk quantities for resale in your retail stores",
        "requirements": [
            "Valid retail business license",
            "Physical store location or established online presence",
            "Minimum order value capability",
            "Good credit standing",
            "Fashion retail experience preferred"
        ],
        "benefits": [
            "40-60% discount from retail prices",
            "Exclusive wholesale-only designs",
            "Flexible payment terms (30-day credit)",
            "Marketing support materials",
            "Seasonal collection previews",
            "Volume-based additional discounts"
        ],
        "minimum_order": "PKR 50,000 per order (approximately 30-50 pieces)",
        "contact": "wholesale@soansuture.com",
        "pricing_tiers": {
            "tier_1": "PKR 50,000-100,000: 40% discount",
            "tier_2": "PKR 100,000-250,000: 50% discount", 
            "tier_3": "PKR 250,000+: 60% discount"
        }
    },

    # FRANCHISE OPPORTUNITIES
    "franchise": {
        "category": "Business Expansion",
        "description": "Open your own Soan Suture retail outlet with our brand, products, and support system",
        "requirements": [
            "Investment capital of PKR 2,000,000-5,000,000",
            "Prime retail location (minimum 800 sq ft)",
            "Business management experience",
            "Commitment to brand standards",
            "Local market knowledge",
            "Clean financial background"
        ],
        "benefits": [
            "Established brand recognition",
            "Complete business setup support",
            "Training for you and your staff",
            "Ongoing marketing support",
            "Exclusive territory protection",
            "Proven business model"
        ],
        "minimum_order": "Initial inventory: PKR 500,000",
        "contact": "franchise@soansuture.com",
        "roi_expectation": "20-30% annual return on investment",
        "territory": "Exclusive rights within 5km radius"
    },

    # RETAIL PARTNERSHIPS (for existing stores)
    "retail_partnership": {
        "category": "Partnership", 
        "description": "Stock Soan Suture products in your existing retail store with consignment or wholesale terms",
        "requirements": [
            "Established clothing retail store",
            "Good foot traffic location",
            "Target customers interested in Pakistani fashion",
            "Professional store presentation",
            "Sales staff willing to learn about products"
        ],
        "benefits": [
            "No upfront payment (consignment option)",
            "35% profit margin on sales",
            "Point-of-sale materials provided",
            "Staff training on products",
            "Flexible return policy on unsold items",
            "Seasonal collection updates"
        ],
        "minimum_order": "20 pieces mixed collection (consignment) OR PKR 30,000 (wholesale)",
        "contact": "retail@soansuture.com"
    },

    # FACTORY VISITS/TOURS
    "factory_visit": {
        "category": "Business Service",
        "description": "Visit our manufacturing facility in Multan to see production process and discuss custom orders",
        "requirements": [
            "Serious business inquiry (minimum order intent)",
            "Advance booking (48 hours notice)",
            "Valid identification",
            "Business credentials verification"
        ],
        "benefits": [
            "See quality control processes",
            "Meet with production managers",
            "Discuss custom manufacturing",
            "Sample product testing",
            "Cost negotiation opportunities"
        ],
        "minimum_order": "Intent for PKR 100,000+ order after visit",
        "contact": "factory@soansuture.com",
        "schedule": "Monday-Friday, 10AM-4PM",
        "location": "Soan Suture Manufacturing Unit, Industrial Area, Multan"
    },

    # CUSTOM MANUFACTURING
    "custom_manufacturing": {
        "category": "Manufacturing Service",
        "description": "We manufacture custom clothing designs for your brand using our facilities and expertise",
        "requirements": [
            "Detailed design specifications",
            "Quality fabric selection",
            "Minimum quantity commitment", 
            "Lead time flexibility (4-8 weeks)",
            "Payment terms acceptance"
        ],
        "benefits": [
            "Professional tailoring expertise",
            "Quality fabric sourcing",
            "Competitive manufacturing rates",
            "Scalable production capacity",
            "Quality assurance processes"
        ],
        "minimum_order": "100 pieces per design",
        "contact": "manufacturing@soansuture.com",
        "pricing": "Varies by complexity - PKR 800-2500 per piece"
    },

    # EXPORT/DISTRIBUTOR
    "export_distribution": {
        "category": "International Business",
        "description": "Become our official distributor for international markets outside Pakistan",
        "requirements": [
            "Established distribution network in target country",
            "Import/export license",
            "Fashion industry connections",
            "Minimum annual commitment",
            "Financial stability verification"
        ],
        "benefits": [
            "Exclusive territory rights",
            "Competitive distributor pricing",
            "Marketing support for your market",
            "Shipping and logistics support",
            "Product customization for local preferences"
        ],
        "minimum_order": "PKR 500,000 initial order, PKR 2,000,000 annual commitment",
        "contact": "export@soansuture.com",
        "target_markets": ["Middle East", "North America", "Europe", "Australia"]
    },

    # ==========================================
    # RARE CUSTOMER SUPPORT CASES (Human Agent)
    # ==========================================

    # PAYMENT ISSUES
    "payment_issues": {
        "category": "Customer Support",
        "description": "Complex payment problems requiring manual investigation and resolution",
        "common_cases": [
            "Failed payment but amount debited",
            "Refund not received after 10 business days", 
            "Wrong amount charged",
            "Payment gateway errors",
            "International payment issues",
            "Bulk order payment arrangements"
        ],
        "resolution_process": "Investigation → Bank verification → Manual adjustment → Customer notification",
        "escalation_criteria": [
            "Payment disputes above PKR 10,000",
            "Technical payment gateway failures",
            "International transaction issues",
            "Legal payment disputes"
        ],
        "contact": "payments@soansuture.com",
        "sla": "Resolution within 3-5 business days",
        "required_info": ["Order ID", "Transaction ID", "Payment method", "Amount", "Date"]
    },

    # DELIVERY COMPLICATIONS  
    "delivery_issues": {
        "category": "Customer Support", 
        "description": "Complex shipping and delivery problems beyond standard tracking issues",
        "common_cases": [
            "Package lost by courier service",
            "Damaged items during shipping",
            "Wrong delivery address (customer error)",
            "Delivery to remote/difficult locations", 
            "Customs issues for international orders",
            "Multiple failed delivery attempts"
        ],
        "resolution_process": "Courier investigation → Insurance claim → Replacement/refund decision",
        "escalation_criteria": [
            "Orders above PKR 15,000 value",
            "Repeated delivery failures",
            "International shipping complications",
            "Damaged high-value items"
        ],
        "contact": "logistics@soansuture.com", 
        "sla": "Resolution within 7-10 business days",
        "required_info": ["Order ID", "Tracking number", "Delivery address", "Issue description", "Photos if damaged"]
    },

    # PRODUCT QUALITY ISSUES
    "product_quality_issues": {
        "category": "Customer Support",
        "description": "Serious product defects, quality complaints, and manufacturing issues",
        "common_cases": [
            "Fabric defects or color bleeding",
            "Stitching problems or tears",
            "Size inconsistencies vs. size chart",
            "Wrong product sent",
            "Missing accessories/parts",
            "Allergic reactions to fabric/dyes"
        ],
        "resolution_process": "Photo review → Quality team assessment → Replacement/refund/repair decision",
        "escalation_criteria": [
            "Safety concerns (allergic reactions)",
            "Bulk order quality issues", 
            "Repeated quality complaints from same customer",
            "Designer/premium collection issues"
        ],
        "contact": "quality@soansuture.com",
        "sla": "Initial response within 24 hours, resolution within 5-7 days",
        "required_info": ["Order ID", "Product details", "Photos of issue", "Description of problem"]
    },

    # ACCOUNT & ORDER DISPUTES
    "account_disputes": {
        "category": "Customer Support",
        "description": "Complex account issues, order history problems, and access disputes",
        "common_cases": [
            "Cannot access account after multiple attempts",
            "Order history missing or incorrect",
            "Unauthorized account changes",
            "Duplicate charges for same order",
            "Account merger requests",
            "Forgotten order details but need support"
        ],
        "resolution_process": "Identity verification → Account investigation → Manual correction",
        "escalation_criteria": [
            "Suspected fraudulent activity",
            "High-value customer accounts (5+ orders)",
            "Business account issues",
            "Legal requests for account information"
        ],
        "contact": "accounts@soansuture.com",
        "sla": "Resolution within 2-3 business days",
        "required_info": ["Email address", "Phone number", "Previous order details", "ID verification"]
    },

    # RETURN & EXCHANGE COMPLICATIONS
    "return_complications": {
        "category": "Customer Support", 
        "description": "Complex return cases that don't fit standard return policy",
        "common_cases": [
            "Return after 30-day policy expires",
            "Items worn/altered but customer claims defect",
            "Return of custom/personalized items",
            "Bulk return from wholesale customers", 
            "International return shipping issues",
            "Lost return package by courier"
        ],
        "resolution_process": "Case review → Policy exception consideration → Manager approval → Resolution",
        "escalation_criteria": [
            "High-value returns (above PKR 20,000)",
            "Policy exception requests",
            "Wholesale customer returns",
            "Legal threat related to returns"
        ],
        "contact": "returns@soansuture.com",
        "sla": "Review within 3-5 business days", 
        "required_info": ["Original order details", "Reason for late return", "Product condition", "Photos"]
    },

    # LEGAL & COMPLIANCE ISSUES
    "legal_compliance": {
        "category": "Customer Support",
        "description": "Legal matters, compliance issues, and formal complaints requiring legal review",
        "common_cases": [
            "Customer threatening legal action",
            "Warranty claims beyond standard terms",
            "Intellectual property disputes",
            "Data privacy requests (GDPR-style)",
            "Consumer court notices",
            "Media complaints or public reviews disputes"
        ],
        "resolution_process": "Legal team review → Risk assessment → Authorized response → Documentation",
        "escalation_criteria": [
            "Any legal threats or notices",
            "Media attention or viral complaints",
            "Government inquiry or compliance check",
            "Intellectual property claims"
        ],
        "contact": "legal@soansuture.com",
        "sla": "Immediate escalation, response within 24-48 hours",
        "required_info": ["All correspondence", "Legal documents if any", "Customer details", "Case history"]
    }
}


