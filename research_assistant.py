import time

class MockAgent:
    def __init__(self, name, role):
        self.name = name
        self.role = role

    def act(self, action_desc, output_data):
        print(f"\n[+] {self.name} ({self.role}) is working...")
        time.sleep(1.5) # Simulates processing time
        print(f"    Action: {action_desc}")
        print(f"    Output:\n{output_data}")
        time.sleep(1)

print("="*60)
print("INITIALIZING OPENCLAW 7-AGENT RESEARCH SYSTEM (SIMULATION)")
print("="*60)

# Initialize Agents 
agent1 = MockAgent("Agent 1", "Query Coordinator")
agent2 = MockAgent("Agent 2", "Search Agent A (Scholar)")
agent3 = MockAgent("Agent 3", "Search Agent B (arXiv)")
agent4 = MockAgent("Agent 4", "Reference Verification")
agent5 = MockAgent("Agent 5", "Ranking Agent")
agent6 = MockAgent("Agent 6", "Synthesis Agent")
agent7 = MockAgent("Agent 7", "Data/Evidence Agent")

user_input = "Prompt injection defenses in multi-agent AI systems"
print(f"\n[USER INPUT]: {user_input}")

# Step 1: Coordinator [cite: 63-65, 91]
agent1.act("Generating search plan", 
           "    Keywords: ['prompt injection', 'multi-agent security', 'LLM agent defense']\n"
           "    Plan: Search Scholar and arXiv independently.")

# Step 2: Searchers [cite: 66-69, 92]
agent2.act("Fetching papers from Google Scholar", 
           "    1. 'Defending the Agentic Loop' (2025) - [Link]\n"
           "    2. 'Malicious Prompts in OpenClaw' (2024) - [Link]")
agent3.act("Fetching papers from arXiv", 
           "    3. 'Fake Paper on AI Security' (2026) - [Invalid DOI]\n"
           "    4. 'Context Windows and Injection' (2025) - [Link]")

# Step 3: Verification [cite: 70-72, 93]
agent4.act("Verifying references and citations", 
           "    VERIFIED: Papers 1, 2, 4\n"
           "    REJECTED (Hallucination Detected): Paper 3 ('Fake Paper...')")

# Step 4: Ranking [cite: 73-74, 94]
agent5.act("Scoring verified papers", 
           "    Top Rank: 'Defending the Agentic Loop' (Highest relevance score)")

# Step 5: Synthesis [cite: 75-77, 95]
agent6.act("Drafting paper outline", 
           "    I. Introduction to Multi-Agent Risks\n"
           "    II. Threat Model: Prompt Injection\n"
           "    III. Mitigation Strategies (HITL, Parsing)")

# Step 6: Data/Evidence [cite: 78-79, 96]
agent7.act("Locating datasets", 
           "    - Agent-Sec Benchmark Repository (GitHub)\n"
           "    - LLM Attack Dataset v2 (HuggingFace)")

print("\n" + "="*60)
print("SYSTEM WORKFLOW COMPLETE. AWAITING USER REVIEW.")
print("="*60)
