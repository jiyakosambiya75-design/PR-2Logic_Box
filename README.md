# PR-2Logic_Box
📦 Logic Box
A super-lightweight, zero-dependency Python rule engine designed to evaluate dynamic conditional logic and complex business rules using clean, human-readable Python dictionaries or JSON structures. ✨

🌟 Overview
Eliminate messy, hardcoded, and deep nested if-else blocks inside your application layer.
🛑 With Logic Box, you can completely externalize your application rules, save them dynamically in databases (SQL or NoSQL), and modify business workflows on the fly without deploying new code or restarting your production servers. 🚀

It is built specifically for configuration-driven applications, access control lists (ACLs), dynamic pricing engines, and multi-step validation systems.

✨ Key Features
🎯 Minimal API Entrypoint: Only one primary evaluation function (evaluate) to learn, maintain, and integrate.

🌳 Deep Hierarchical Nesting: Unlimited chaining of multi-level AND and OR logic gates to form highly structured decision matrices.

🔌 Native JSON Compatibility: Rules are constructed as basic Python dictionaries, making them fully compatible with JSON serialization, MongoDB documents, PostgreSQL JSONB formats, or system YAML files.

🛡️ Robust Type & Error Resilience: Fails safely when fields are absent or data types clash during critical evaluation tasks.

⚡ Absolute Pure Python Architecture: Built with zero external dependencies, minimizing your supply-chain vulnerabilities while ensuring rapid execution speeds.

🧵 Thread-Safe Evaluations: Read-only structure design guarantees thread safety across concurrent web worker threads (Gunicorn, Uvicorn).

📥 Installation

You can install the stable package build directly from PyPI using pip:

pip install logic-box
For package management setups using modern tools like Poetry, Pipenv, or Hatch:

# 🦄 Using Poetry
poetry add logic-box

# 🐍 Using Pipenv
pipenv install logic-box
🛠️ Quick Start
The fastest way to evaluate a standard validation layout against an incoming user profile data source. ✨

from logic_box import evaluate

# 1️⃣ Define your logical rule configuration structure
rules = {
    "operator": "AND",
    "conditions": [
        {"field": "age", "op": ">=", "value": 18},
        {"field": "status", "op": "==", "value": "active"}
    ]
}

# 2️⃣ Provide the current user data payload
user_data = {
    "age": 21,
    "status": "active"
}

# 3️⃣ Evaluate dynamically in a single execution step
is_eligible = evaluate(rules, user_data)
print(is_eligible)  # 🎯 Output: True
💡 Advanced Nesting (Complex Logic Trees)
For production-level validation scenarios, you can easily nest rule dictionary parameters inside other operator definitions to model intricate conditional pathways. 🔄

'''python from logic_box import evaluate

🗺️ Logical goal: (Age >= 18 AND status == 'active') OR (is_admin == True)
complex_rules = { "operator": "OR", "conditions": [ { "operator": "AND", "conditions": [ {"field": "age", "op": ">=", "value": 18}, {"field": "status", "op": "==", "value": "active"} ] }, {"field": "is_admin", "op": "==", "value": True} ] }

Test with a user context profile that matches the secondary OR pathway condition 🔍
test_user = { "age": 16, "status": "inactive", "is_admin": True }

result = evaluate(complex_rules, test_user) print(result) # 🎯 Output: True '''
🗄️ Real-World Application: Database & JSON Strategy
Because the schema natively matches the standard JSON syntax specification, you can store your conditional logic blocks directly within a database layer and load them on demand. 💾

🪵 Parse the JSON layout directly into a standard Python native dictionary
rule_config = json.loads(json_rule_string)

🛒 Active customer context payload to process
customer_cart = { "cart_total": 149.99, "country": "IN" }

⚡ Execute dynamic coupon/discount eligibility criteria
apply_discount = evaluate(rule_config, customer_cart)

if apply_discount: print("🎉 Success: 10% discount profile applied to checking workflow!") else: print("⚠️ Notice: Customer cart did not pass rule qualifications.")

📝 Comprehensive Operators Matrix
🛠️ Operator Token	📖 Functional Description	🔍 Real-World Syntax Sample
==	Evaluates absolute strict equality	{"field": "role", "op": "==", "value": "premium"}
!=	Evaluates absolute strict inequality	{"field": "tier", "op": "!=", "value": "guest"}
>	Evaluates strictly greater than	{"field": "score", "op": ">", "value": 85}
<	Evaluates strictly less than	{"field": "attempts", "op": "<", "value": 3}
>=	Evaluates greater than or exactly equal to	{"field": "balance", "op": ">=", "value": 500}
<=	Evaluates less than or exactly equal to	{"field": "items_count", "op": "<=", "value": 10}
in	Validates target existence inside a target list	{"field": "region", "op": "in", "value": ["NY", "CA"]}
not_in	Validates non-existence inside a target list	{"field": "domain", "op": "not_in", "value": ["spam.com"]}
🛡️ Error Resiliency & Exception Profiles
Logic Box ensures your processing sequence never crashes unexpectedly due to silent failures. ⚠️ When an invalid variable layout occurs or an operational field is missing from your payload, clear explicit exceptions are immediately thrown so your wrapper software layers can gracefully fallback. 🛡️

🧪 Architecture Layout & Testing Suite
To ensure smooth enterprise onboarding, Logic Box contains a complete local validation architecture out of the box. Follow this folder layout blueprint for adding customized functional rules to the package engine framework: 🗂️

logic-box/
│
├── src/
│   └── logic_box/
│       ├── __init__.py          # 📦 Exports internal library functions
│       ├── engine.py            # 🔥 Primary core validation mechanics
│       ├── operators.py         # ⚙️ Functional dictionary containing parsing methods
│       └── exceptions.py        # 🛡️ System custom exception classes
│
├── tests/
│   ├── __init__.py
│   ├── test_engine.py           # 🧪 Evaluation engine validation scenarios
│   └── test_operators.py        # ⚙️ Functional checks on comparative operations
│
├── README.md
├── pyproject.toml
└── LICENSE


## 👤 Author

*Jiya*

- linkdin: www.linkedin.com/in/jiya-kosambiya-86306141b 
- Email: jiyakosambiya75@gmail.com


## 🗺️ Extended Development Roadmap

Our developer community works actively to deliver modern features. Here is what you can expect in future releases of the Logic Box ecosystem: 🗺️

- [ ] 🔌 **Custom Plugin Operations**: Allow creators to register custom Python functions globally as evaluation tokens dynamically.
- [ ] 🔍 **Regular Expression Core Rules**: Introducing regex matching functionality tokens (`regex_match`, `regex_search`).
- [ ] 🕸️ **Context Variable Traversal**: Deep lookup validation rules support via standard dot notation (`{"field": "user.profile.meta.age"}`).
- [ ] ⚡ **Performance Caching Integration**: Optional native caching integration loops to accelerate identical lookup evaluations across active workflows.

---
Explaintion video : https://drive.google.com/file/d/1soon2wPdZ9XrQZhoyCwjzFifvmt4qoJ6/view?usp=drivesdk


## 🤝 Contribution Guidelines

We love open-source collaboration! 💖 If you are interested in refining code components or writing documentation:

1. 🍴 Fork the logic-box code repository.
2. 🌿 Initialize your descriptive local development git branch (`git checkout -b feature/AddedNewLogicalRule`).
3. 💾 Commit your code corrections tracking clear messages (`git commit -m 'Committed helpful logical fix'`).
4. 🚀 Push the functional update directly upstream (`git push origin feature/AddedNewLogicalRule...

---

