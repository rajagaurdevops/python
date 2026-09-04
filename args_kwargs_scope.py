"""
===================================================================================
🐍 PYTHON ADVANCED FUNCTIONS: ARGS, KWARGS & VARIABLE SCOPE MASTER GUIDE
===================================================================================
Topics Covered:
1. Positional vs Keyword Arguments
2. Variable-Length Positional Arguments (*args)
3. Variable-Length Keyword Arguments (**kwargs)
4. Combining Regular Arguments, *args, and **kwargs (Ordering Rule)
5. Python Scope (LEGB Rule: Local, Enclosing, Global, Built-in)
6. Modifying Global Variables (global keyword)
7. Enclosing Scope & Closures (nonlocal keyword)
===================================================================================
"""

# ===================================================================================
# 1. POSITIONAL VS KEYWORD ARGUMENTS
# ===================================================================================
"""
• Positional Arguments: Passed to functions based on their POSITION/ORDER.
  If order is wrong, the values will be assigned to the wrong parameters!
• Keyword Arguments: Passed with the parameter NAME (key=value).
  Order does NOT matter because Python maps by parameter name.
"""

print("=" * 70)
print("1. POSITIONAL VS KEYWORD ARGUMENTS")
print("=" * 70)

# Real-Life Example 1: E-Commerce Bill Calculator
def calculate_bill(product_name, price, discount=0.0, tax_rate=0.05):
    """Calculates final price after tax and discount."""
    tax = price * tax_rate
    total = (price + tax) - discount
    print(f"Product: {product_name} | Base: ${price} | Tax: ${tax:.2f} | Discount: ${discount} | Total: ${total:.2f}")
    return total

# 1. Calling with Positional Arguments (Order Matters: product_name, price)
print("\n--- Positional Call ---")
calculate_bill("Laptop", 1200.0, 50.0, 0.08)

# 2. Calling with Keyword Arguments (Order DOES NOT matter)
print("\n--- Keyword Call (Any Order) ---")
calculate_bill(tax_rate=0.10, price=800.0, discount=20.0, product_name="Smartphone")

# Real-Life Example 2: User Account Creation
def create_account(username, email, role="Viewer", is_active=True):
    print(f"Account Created -> User: {username}, Email: {email}, Role: {role}, Active: {is_active}")

create_account("alice", "alice@example.com") # Uses defaults for role & is_active
create_account("bob", "bob@example.com", role="Admin", is_active=False)


# ===================================================================================
# 2. PYTHON *args (VARIABLE-LENGTH POSITIONAL ARGUMENTS)
# ===================================================================================
"""
What is *args?
• The asterisk (*) is an unpacking/packing operator.
• *args allows a function to accept ANY number of POSITIONAL arguments.
• Inside the function, 'args' is received as a TUPLE.
• You can name it anything (e.g. *numbers), but *args is standard Python convention.
"""

print("\n" + "=" * 70)
print("2. VARIABLE-LENGTH POSITIONAL ARGUMENTS (*args)")
print("=" * 70)

# Real-Life Example 1: Shopping Cart Total Calculator
def calculate_cart_total(*item_prices):
    """Accepts any number of item prices and calculates total with sum()."""
    print(f"Items tuple received: {item_prices} | Type: {type(item_prices)}")
    total = sum(item_prices)
    return total

cart1 = calculate_cart_total(19.99, 45.50, 5.00)
print(f"Cart 1 Total: ${cart1:.2f}\n")

cart2 = calculate_cart_total(10.0, 20.0, 30.0, 40.0, 50.0, 5.0)
print(f"Cart 2 Total: ${cart2:.2f}\n")


# Real-Life Example 2: Server Multi-Message Logger
def server_log(log_level, *messages):
    """Logs multiple alert messages with a specific log level."""
    print(f"[{log_level.upper()}] Logs:")
    for msg in messages:
        print(f"  --> {msg}")

server_log("INFO", "Server started on port 8080", "Database connected", "Worker pool ready")
server_log("ERROR", "Disk usage exceeded 90%", "High memory latency detected")


# Real-Life Example 3: Math Statistics (Average Finder)
def find_average(*numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

print(f"\nAverage score (85, 90, 78, 92, 88): {find_average(85, 90, 78, 92, 88):.2f}")


# ===================================================================================
# 3. PYTHON **kwargs (VARIABLE-LENGTH KEYWORD ARGUMENTS)
# ===================================================================================
"""
What is **kwargs?
• The double asterisk (**) accepts ANY number of KEYWORD arguments (key=value).
• Inside the function, 'kwargs' is received as a standard DICTIONARY.
• Ideal when you don't know in advance what metadata or configurations will be passed.
"""

print("\n" + "=" * 70)
print("3. VARIABLE-LENGTH KEYWORD ARGUMENTS (**kwargs)")
print("=" * 70)

# Real-Life Example 1: Cloud Virtual Machine / Server Provisioner
def provision_server(server_name, **server_specs):
    """Provisions a cloud server with dynamic configuration options."""
    print(f"\n--- Provisioning Server: '{server_name}' ---")
    print(f"Raw kwargs dict: {server_specs} | Type: {type(server_specs)}")
    
    for key, value in server_specs.items():
        # Capitalize key for clean display
        print(f"  • {key.replace('_', ' ').title()}: {value}")

provision_server(
    "web-prod-01",
    cpu="8 vCPU",
    ram="32 GB",
    storage="500 GB NVMe",
    os="Ubuntu 22.04 LTS",
    region="us-east-1",
    public_ip=True
)

provision_server(
    "redis-cache",
    cpu="2 vCPU",
    ram="8 GB",
    region="eu-central-1"
)


# Real-Life Example 2: Dynamic User Profile Builder
def build_user_profile(username, **attributes):
    print(f"\n--- User Profile: @{username} ---")
    for key, value in attributes.items():
        print(f"  {key.capitalize()}: {value}")

build_user_profile(
    "rajagaur",
    role="DevOps Engineer",
    skills=["Docker", "Kubernetes", "Terraform", "Python"],
    location="India",
    github="github.com/rajagaurdevops"
)


# ===================================================================================
# 4. COMBINING REGULAR ARGUMENTS, *args, AND **kwargs
# ===================================================================================
"""
CRITICAL RULE: The parameter order in Python MUST be:
  def function_name(positional_args, *args, default_args=val, **kwargs):
                    └────── 1 ──────┘  └─2─┘  └────── 3 ─────┘  └── 4 ───┘
"""

print("\n" + "=" * 70)
print("4. COMBINING REGULAR ARGUMENTS, *args, AND **kwargs")
print("=" * 70)

# Real-Life Example: DevOps CI/CD Deployment Dispatcher
def deploy_application(app_name, environment, *deploy_tags, notify_slack=True, **cluster_meta):
    """
    Combines:
    - Positional: app_name, environment
    - *args: deploy_tags (e.g. 'v1.4', 'hotfix', 'k8s')
    - Default keyword: notify_slack=True
    - **kwargs: cluster_meta (e.g. cluster_id='prod-k8s', region='us-west-2')
    """
    print(f"\n🚀 DEPLOYMENT INITIATED: {app_name.upper()} -> [{environment.upper()}]")
    print(f"   Tags / Versions : {', '.join(deploy_tags) if deploy_tags else 'None'}")
    print(f"   Slack Alert     : {'ENABLED' if notify_slack else 'DISABLED'}")
    print("   Cluster Metadata:")
    for key, val in cluster_meta.items():
        print(f"     - {key}: {val}")

# Calling the function with all argument types
deploy_application(
    "Payment-Gateway-API",        # Positional 1 (app_name)
    "Production",                 # Positional 2 (environment)
    "v2.1.0", "stable", "auth-fix", # *args (deploy_tags)
    notify_slack=True,            # Default Keyword Argument
    cluster_name="eks-prod-east", # **kwargs (cluster_meta)
    nodes=12,                     # **kwargs
    namespace="finance"           # **kwargs
)


# ===================================================================================
# 5. PYTHON SCOPE (LEGB RULE: LOCAL, ENCLOSING, GLOBAL, BUILT-IN)
# ===================================================================================
"""
Python resolves variables using the LEGB Rule:
L - Local: Variables created inside the current function.
E - Enclosing: Variables in the outer function (for nested functions).
G - Global: Variables defined at the top-level of the script/module.
B - Built-in: Predefined names in Python (e.g. print, len, range, sum).
"""

print("\n" + "=" * 70)
print("5. PYTHON SCOPE (LOCAL VS GLOBAL)")
print("=" * 70)

# Global Variable
app_env = "Production"
db_port = 5432

def configure_sandbox():
    # Local Variable (Shadows the global variable INSIDE this function only)
    app_env = "Development-Sandbox"
    local_worker_id = "worker-09"
    print(f"[Inside Function]  app_env: {app_env} (Local variable)")
    print(f"[Inside Function]  local_worker_id: {local_worker_id}")
    print(f"[Inside Function]  db_port: {db_port} (Read from Global scope)")

configure_sandbox()

# Outside the function, global app_env is untouched!
print(f"[Outside Function] app_env: {app_env} (Global variable remained unchanged)")


# ===================================================================================
# 6. MODIFYING GLOBAL VARIABLES (global KEYWORD)
# ===================================================================================
"""
Why the 'global' keyword?
• By default, you can READ a global variable inside a function.
• But if you try to ASSIGN/MODIFY it, Python creates a new local variable instead.
• Use 'global var_name' to tell Python to modify the actual top-level global variable.
"""

print("\n" + "=" * 70)
print("6. MODIFYING GLOBAL VARIABLES (global KEYWORD)")
print("=" * 70)

# Global API Request Counter
api_request_count = 0
system_status = "HEALTHY"

def handle_api_request(endpoint):
    global api_request_count, system_status
    api_request_count += 1
    print(f"Handled request to: '{endpoint}' | Total requests processed: {api_request_count}")
    
    if api_request_count > 2:
        system_status = "HIGH_TRAFFIC"

print(f"Initial State: Requests={api_request_count}, Status={system_status}")
handle_api_request("/api/v1/users")
handle_api_request("/api/v1/products")
handle_api_request("/api/v1/checkout")
print(f"Final Global State: Requests={api_request_count}, Status={system_status}")


# ===================================================================================
# 7. ENCLOSING SCOPE & CLOSURES (nonlocal KEYWORD)
# ===================================================================================
"""
What is 'nonlocal'?
• Used in NESTED functions to modify a variable in the ENCLOSING (outer) function.
• Unlike 'global', 'nonlocal' only searches the outer function scopes, not the global scope.
• Enables powerful closures (stateful functions without classes).
"""

print("\n" + "=" * 70)
print("7. ENCLOSING SCOPE & CLOSURES (nonlocal KEYWORD)")
print("=" * 70)

# Real-Life Example 1: Stateful Bank Account Balance Tracker (Closure)
def create_bank_account(account_holder, initial_balance=0.0):
    """Outer function holding state in enclosing scope."""
    balance = initial_balance  # Enclosing variable

    def transaction(amount, transaction_type="deposit"):
        """Inner function modifying enclosing balance using nonlocal."""
        nonlocal balance
        if transaction_type == "deposit":
            balance += amount
            print(f"[{account_holder}] +Deposited: ${amount:.2f} | Balance: ${balance:.2f}")
        elif transaction_type == "withdraw":
            if amount <= balance:
                balance -= amount
                print(f"[{account_holder}] -Withdrew: ${amount:.2f} | Balance: ${balance:.2f}")
            else:
                print(f"[{account_holder}] ❌ Declined: Insufficient funds for ${amount:.2f}")
        return balance

    return transaction

# Create independent bank account instances
raja_account = create_bank_account("Raja", 500.0)
alice_account = create_bank_account("Alice", 1000.0)

print("\n--- Raja's Account Activity ---")
raja_account(200.0, "deposit")   # 700.0
raja_account(150.0, "withdraw")  # 550.0
raja_account(800.0, "withdraw")  # Declined

print("\n--- Alice's Account Activity (Separate State) ---")
alice_account(500.0, "withdraw") # 500.0


# Real-Life Example 2: Auto-Incrementing Unique ID Generator
def id_generator(prefix="TICKET"):
    last_id = 1000  # Enclosing scope variable

    def next_id():
        nonlocal last_id
        last_id += 1
        return f"{prefix}-{last_id}"

    return next_id

ticket_gen = id_generator("INCIDENT")
print(f"\nGenerated ID: {ticket_gen()}")  # INCIDENT-1001
print(f"Generated ID: {ticket_gen()}")  # INCIDENT-1002
print(f"Generated ID: {ticket_gen()}")  # INCIDENT-1003

print("\n" + "=" * 70)
print("✅ ALL CONCEPTS & REAL-LIFE EXAMPLES EXECUTED SUCCESSFULLY!")
print("=" * 70)

