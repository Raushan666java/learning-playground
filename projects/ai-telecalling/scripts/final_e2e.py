"""Final end-to-end test on fresh database."""
import httpx, json, sys, time
sys.stdout.reconfigure(encoding="utf-8")

base = "http://localhost:8000"
passed = 0
failed = 0

def test(name, method, url, body=None, files=None):
    global passed, failed
    try:
        if method == "GET":
            r = httpx.get(url, follow_redirects=True, timeout=10)
        elif method == "POST":
            if files:
                r = httpx.post(url, files=files, timeout=10)
            else:
                r = httpx.post(url, json=body, timeout=10)
        elif method == "DELETE":
            r = httpx.delete(url, timeout=10)
        else:
            r = httpx.request(method, url, timeout=10)
        if r.status_code == 200:
            passed += 1
            try:
                data = r.json()
                summary = json.dumps(data, default=str)[:120]
                print(f"  PASS  {name}  -> {summary}")
            except:
                print(f"  PASS  {name}  -> {r.status_code} ({len(r.content)} bytes)")
            return r
        else:
            failed += 1
            print(f"  FAIL  {name}  -> {r.status_code}: {r.text[:150]}")
            return r
    except Exception as e:
        failed += 1
        print(f"  FAIL  {name}  -> {e}")
        return None

print("=" * 60)
print("  PHASE 1: Basic API health")
print("=" * 60)
test("Health check", "GET", f"{base}/api/health")
test("Root endpoint", "GET", f"{base}/")

print("\n" + "=" * 60)
print("  PHASE 2: Agent Builder Flow")
print("=" * 60)

# Create company
r = test("Create company", "POST", f"{base}/api/companies", {
    "name": "AI Academy", "description": "AI Engineering courses",
    "website": "aiacademy.in", "location": "India"
})
company_id = r.json()["id"] if r else None

# Create product
r = test("Create product", "POST", f"{base}/api/products", {
    "company_id": company_id, "name": "AI Engineering Course",
    "features": "RAG, Agents, MLOps, LangChain",
    "benefits": "Placement ready in 3 months",
    "pricing": "Rs 15,000", "demo_info": "Free demo this Saturday"
})
product_id = r.json()["id"] if r else None

# Create target
r = test("Create target customer", "POST", f"{base}/api/target-customers", {
    "company_id": company_id, "industry": "IT/Tech",
    "business_size": "10-50", "location": "Bangalore",
    "profile_description": "Startup CTOs"
})
target_id = r.json()["id"] if r else None

# Auto-generate agent
r = test("Auto-generate agent", "POST",
    f"{base}/api/agents/auto-generate?company_id={company_id}&product_id={product_id}&target_customer_id={target_id}&language=en&tone=professional")
agent_id = r.json()["id"] if r else None

# Add knowledge
for cat_q_a in [
    ("faq", "What is the course duration?", "3 months, with 2 hours daily sessions."),
    ("faq", "Do you provide placement?", "Yes, 85% placement rate."),
    ("faq", "What are the prerequisites?", "Basic programming knowledge."),
    ("objection", "Too expensive", "EMI options available. ROI is huge."),
    ("objection", "Not interested", "No problem. Can I send you the brochure?"),
]:
    test(f"Knowledge: {cat_q_a[1][:25]}", "POST", f"{base}/api/knowledge", {
        "agent_config_id": agent_id, "category": cat_q_a[0],
        "question": cat_q_a[1], "answer": cat_q_a[2], "priority": 10
    })

# Verify all data
test("List companies", "GET", f"{base}/api/companies")
test("List products", "GET", f"{base}/api/products?company_id={company_id}")
test("List agents", "GET", f"{base}/api/agents")

print("\n" + "=" * 60)
print("  PHASE 3: Chat with AI Agent (mock mode)")
print("=" * 60)

# Multi-turn conversation
conversation = []
msgs = [
    ("Hello, I am Rahul from TechCorp.", "INTRODUCTION"),
    ("I am a developer with 2 years experience. What is your course about?", "DISCOVER_NEED"),
    ("Sounds interesting. What is the price?", "QUALIFY"),
    ("I want to book a demo!", "BOOK_DEMO"),
]

for user_msg, expected_state in msgs:
    conversation.append({"role": "user", "content": user_msg})
    r = test(f"Chat: {user_msg[:40]}", "POST", f"{base}/api/chat", {
        "agent_config_id": agent_id,
        "messages": conversation,
        "customer_name": "Rahul"
    })
    if r and r.status_code == 200:
        data = r.json()
        conversation.append({"role": "assistant", "content": data["reply"]})
        score = data["lead_score"]
        tools = data["tools_called"]
        print(f"         State={data['current_state']} Score={score} Tools={tools}")

print("\n" + "=" * 60)
print("  PHASE 4: Lead Management + CSV Import")
print("=" * 60)

# Single lead
test("Create lead", "POST", f"{base}/api/leads", {
    "name": "Manual Lead", "phone_number": "+919876543999",
    "email": "manual@test.com", "source": "manual"
})

# CSV import
csv = "name,phone_number,email,company_name\nCSV Lead 1,+919800000001,l1@test.com,A\nCSV Lead 2,+919800000002,l2@test.com,B\nCSV Lead 3,+919800000003,l3@test.com,C"
test("CSV import (3 leads)", "POST", f"{base}/api/leads/import",
     files={"file": ("leads.csv", csv.encode(), "text/csv")})

# List leads
r = test("List all leads", "GET", f"{base}/api/leads")
if r:
    leads = r.json().get("leads", [])
    print(f"         Total leads: {len(leads)}")

print("\n" + "=" * 60)
print("  PHASE 5: Analytics + Dashboard")
print("=" * 60)
test("Cost analytics", "GET", f"{base}/api/analytics/costs")
test("Agent analytics", "GET", f"{base}/api/analytics/agents")
test("Dashboard stats", "GET", f"{base}/api/dashboard")
test("Dashboard HTML", "GET", f"{base}/dashboard")
test("Chat HTML", "GET", f"{base}/chat")
test("Upload page HTML", "GET", f"{base}/leads/upload")

print("\n" + "=" * 60)
print("  PHASE 6: API docs")
print("=" * 60)
test("Swagger UI", "GET", f"{base}/docs")
test("OpenAPI JSON", "GET", f"{base}/openapi.json")

# ── Final summary ──
total = passed + failed
print("\n" + "=" * 60)
print(f"  FINAL RESULT: {passed}/{total} passed, {failed} failed")
print("=" * 60)
if failed == 0:
    print("\n  ALL TESTS PASSED! Platform is fully operational.")
    print(f"  Dashboard: http://localhost:8000/dashboard")
    print(f"  Chat:      http://localhost:8000/chat")
    print(f"  Upload:    http://localhost:8000/leads/upload")
    print(f"  API Docs:  http://localhost:8000/docs")
else:
    print(f"\n  {failed} test(s) failed. Check output above.")
