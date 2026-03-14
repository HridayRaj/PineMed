## Overview 
Project: Autonomous Medicine Purchase Agent
# what we are building 
An AI agent acts as an autonomous commerce orchestrator. Once the optimal pharmacy is selected based on price, insurance coverage, and delivery time, the system initiates a secure checkout using Pine Labs payment APIs. Pine Labs then processes the transaction and settles the payment directly with the merchant.

Tech stack:
- FastAPI backend
- AWS Bedrock for LLM agent
- Mock pharmacy APIs
- Pine Labs payment integration

Flow:
User request → extract medicine → search pharmacies → check insurance → select best pharmacy → create payment link

## architecture
                USER
                  │
                  ▼
          AI Agent System
           
                  │
      ┌───────────┼───────────┐
      ▼           ▼           ▼
 Medicine     Insurance     Pharmacy
 Extraction      Check        Search
                              │
                              ▼
                         MedPay API
                              │
                              ▼
                       Pharmacy Selected
                              │
                              ▼
                       Pine Labs Payment
                              │
                              ▼
                         Order Placed

## UI/UX
- ui/ux code should be written in `F:\pine-hackathon\frontend`
- tech stack - node ,  react js
- build a web app in react , which will contain three pages
  1. Home page - it will contain a chat option where user will enter the medicine name or upload prescription in a file 
    - give a check box (if its a recurring payment)
    - check box if user wants to set recurring date.
  2. subscription - it will contain all the active subscriptions
  3. Orders - it will contain all the active orders
  4. sign up  - it will contain a form , fields inside the form are as follows - Name , email_id , password , submit (button).
  5. follow a color palette of 237227 , white ,427A43
  

## Backend Architecture

Backend code should be written in:
F:\pine-hackathon\server

Tech stack:
- FastAPI
- Python
- Gemini Flash (for LLM agent)
- Mock pharmacy APIs
- Pine Labs MCP client

Project structure:

server/
│
├── main.py
├── agent/
│   └── commerce_agent.py
│
├── tools/
│   ├── pharmacy_tool.py
│   ├── insurance_tool.py
│   ├── decision_tool.py
│   └── payment_tool.py
│
├── services/
│   └── pine_labs_client.py
│
├── models/
│   └── order_model.py
│
└── mock_data/
    └── pharmacies.json


## Backend Responsibilities

The FastAPI backend will act as the orchestration layer.

Responsibilities:

1. Accept user request from frontend
2. Pass request to AI agent
3. AI agent decides which tools to call
4. Tools fetch pharmacy data, insurance info, etc
5. AI agent selects best pharmacy
6. System generates Pine Labs payment link
7. Return checkout link to frontend


### FastAPI Endpoints

### POST /chat

Input:

{
 "user_message": "Refill Metformin"
}

Flow:

1. Request goes to commerce_agent
2. Agent extracts medicine name
3. Agent calls pharmacy tool
4. Agent checks insurance
5. Agent selects best pharmacy
6. Agent creates payment link
7. API returns payment URL


Response:

{
 "medicine": "Metformin",
 "selected_pharmacy": "PharmEasy",
 "price": 195,
 "payment_link": "pine_labs_checkout_url"
}


### GET /orders

Returns list of placed orders.


### GET /subscriptions

Returns recurring medicine subscriptions.



### AI Agent Logic

The AI agent acts as the decision engine.

Responsibilities:

1. Understand user request
2. Extract medicine name
3. Decide which tools to call
4. Compare results
5. Select optimal pharmacy
6. Initiate payment


Agent flow:

User request
 ↓
Extract medicine
 ↓
search_pharmacies()
 ↓
check_insurance()
 ↓
choose_best_pharmacy()
 ↓
create_payment_link()
 ↓
Return result


### Agent Tools

The agent will interact with the system through tools.

### Tool 1: search_pharmacies

Purpose:
Search pharmacies offering the requested medicine.

Returns:

[
 { "pharmacy": "PharmEasy", "price": 195, "delivery": "1 day" },
 { "pharmacy": "Netmeds", "price": 210, "delivery": "2 days" }
]


### Tool 2: check_insurance

Purpose:
Check if medicine is covered by insurance.

Returns:

{
 "covered": true,
 "discount": 20
}


### Tool 3: choose_best_pharmacy

Purpose:
Select best pharmacy based on:

- price
- delivery
- insurance coverage


### Tool 4: create_payment_link

Purpose:
Create Pine Labs checkout link.

Implementation:

Use Pine Labs MCP client or payment API.

Input:

{
 "amount": 195,
 "merchant": "PharmEasy"
}

Return:

{
 "payment_url": "pine_labs_checkout_url"
}



### Mock Pharmacy API

Pharmacy data will be mocked locally.

Example data:

[
 {
  "name": "PharmEasy",
  "medicine": "Metformin",
  "price": 195,
  "delivery_days": 1
 },
 {
  "name": "Netmeds",
  "medicine": "Metformin",
  "price": 210,
  "delivery_days": 2
 }
]



### Payment Flow

Once pharmacy is selected:

1. Backend calls Pine Labs payment tool
2. Pine Labs returns checkout link
3. Backend sends checkout link to frontend
4. User completes payment
5. Order marked as placed



### Demo Flow

User enters:

"Refill Metformin"

System response:

1. Medicine extracted
2. Pharmacies searched
3. Insurance checked
4. Best pharmacy selected
5. Pine Labs payment link generated

User clicks checkout → payment completed → order placed


