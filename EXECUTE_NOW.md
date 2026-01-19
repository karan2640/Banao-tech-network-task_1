# 🚀 EXECUTE NOW - Step by Step

## 5-Minute Setup & Run

### Step 1️⃣: Install Dependencies (30 seconds)

```bash
cd /Users/pranavsharma/Desktop/Python/Assignment
pip install -r requirements.txt
```

**What happens**: Installs `requests` and `pyyaml` packages needed by the framework.

---

### Step 2️⃣: Update Your Credentials (1 minute)

**Open `config.yaml` and update:**

```yaml
credentials:
  username: "testuser123"      # ← Change this to your desired username
  password: "TestPassword@123" # ← Change this to your desired password
```

**Save the file.**

*Note: The framework will automatically register a new user if the username doesn't exist.*

---

### Step 3️⃣: Run the Framework (30 seconds)

```bash
python main.py
```

**That's it! The framework will:**
1. ✅ Register/Login with your credentials
2. ✅ Authenticate and get a token
3. ✅ Demonstrate mock SSH and RDP
4. ✅ Fetch all resources from the API
5. ✅ Find the target virtual service
6. ✅ Disable it
7. ✅ Verify it's disabled
8. ✅ Print a comprehensive summary

---

## Expected Output Example

```
======================================================================
VMware Avi Load Balancer - Test Automation Framework
======================================================================

======================================================================
STEP 1: AUTHENTICATION
======================================================================
✓ Registration successful for user: testuser123
✓ Login successful. Token acquired: a1b2c3d4...

======================================================================
STEP 2: API CLIENT INITIALIZATION
======================================================================
✓ API client initialized

======================================================================
STEP 3: INITIALIZING MOCK COMPONENTS
======================================================================
MOCK_SSH: Connecting to host 192.168.1.10 as admin...
✓ MOCK_SSH: Connection established

...

======================================================================
STEP 5: TEST EXECUTION
======================================================================

======================================================================
STAGE 1: PRE-FETCHER
======================================================================
✓ Pre-Fetcher: Retrieved 5 tenants
✓ Pre-Fetcher: Retrieved 10 virtual services
✓ Pre-Fetcher: Retrieved 3 service engines

======================================================================
STAGE 2: PRE-VALIDATION
======================================================================
Searching for Virtual Service: backend-vs-t1r_1000-1
✓ Found Virtual Service: backend-vs-t1r_1000-1
  UUID: a1b2c3d4-e5f6-7890-1234
  Enabled: true

✓ STAGE 2: PRE-VALIDATION - PASS

======================================================================
STAGE 3: TASK/TRIGGER
======================================================================
Disabling Virtual Service (UUID: a1b2c3d4-e5f6-7890-1234)
✓ Virtual Service updated successfully
  New enabled status: false

======================================================================
STAGE 4: POST-VALIDATION
======================================================================
✓ Virtual Service status verified
  Enabled: false

======================================================================
TEST EXECUTION SUMMARY
======================================================================

Test Case: Test Case 1: Disable Virtual Service
────────────────────────────────────────────────
✓ Pre-Fetcher: PASS
✓ Pre-Validation: PASS
✓ Task/Trigger: PASS
✓ Post-Validation: PASS

======================================================================
Total Results: 4 | Passed: 4 | Failed: 0
======================================================================

✓ All tests passed successfully!
```

---

## What If Something Goes Wrong?

### ❌ "Connection refused" or timeout
- Check internet connection
- Verify: https://semantic-brandea-banao-dc049ed0.koyeb.app/ is accessible
- Try again in a few seconds

### ❌ "Virtual Service not found"
- The target VS might not exist in your sandbox
- The framework will show you what VS names are available
- Update `config.yaml` with a different VS name

### ❌ "Authentication failed"
- Verify username and password in `config.yaml`
- Try different credentials
- Ensure special characters are properly quoted

**See README.md for more troubleshooting help.**

---

## 📊 Verify Everything Works

After running, you should see:
- ✅ **Authentication**: "✓ Login successful"
- ✅ **Mock Components**: "✓ MOCK_SSH/RDP: Connection established"
- ✅ **Pre-Fetcher**: Shows resource counts
- ✅ **Pre-Validation**: "✓ Found Virtual Service..."
- ✅ **Task/Trigger**: "✓ Virtual Service updated successfully"
- ✅ **Post-Validation**: "✓ Virtual Service status verified"
- ✅ **Summary**: "✓ All tests passed successfully!"

---

## 🎯 The Complete Workflow

```
1. START
   ↓
2. AUTHENTICATE
   ├─ Register user (auto, if new)
   └─ Login and get token
   ↓
3. INITIALIZE COMPONENTS
   ├─ API Client
   ├─ Mock SSH/RDP
   └─ Test Engine
   ↓
4. EXECUTE TEST STAGES
   ├─ Stage 1: PRE-FETCHER
   │  └─ Get tenants, VCs, SEs
   ├─ Stage 2: PRE-VALIDATION
   │  └─ Find & verify target VS
   ├─ Stage 3: TASK/TRIGGER
   │  └─ Disable target VS
   └─ Stage 4: POST-VALIDATION
      └─ Confirm VS is disabled
   ↓
5. PRINT RESULTS
   └─ Show summary with PASS/FAIL
   ↓
6. EXIT (Success)
```

---

## 📁 What's in Your Project

```
Assignment/
├── 5 Python source files
├── 1 YAML configuration file
├── 1 requirements.txt
├── 7 documentation files
└── ~3,650+ lines total
```

**All files are ready to use. No additional setup needed!**

---

## ✨ Key Features This Runs

- ✅ **4-Stage Test Workflow** - Pre-Fetcher, Pre-Validation, Task/Trigger, Post-Validation
- ✅ **Parallel Execution** - Can run multiple tests simultaneously (configured in config.yaml)
- ✅ **Mock Components** - SSH and RDP without real connections
- ✅ **Configuration-Driven** - All settings in YAML, no hardcoding
- ✅ **Live API Integration** - Connects to real mock API server
- ✅ **Bearer Token Auth** - Proper authentication flow
- ✅ **Result Summary** - Comprehensive test results report

---

## 💡 Pro Tips

1. **Check available virtual services**: Run once to see what VCs exist, then update `config.yaml` if needed

2. **Parallel execution**: Add more test cases to `config.yaml` and the framework will run them in parallel

3. **Different credentials**: Try with different username/password combinations in `config.yaml`

4. **Review logs**: All output is printed to console. Save it if needed for records.

---

## 🎓 After It Works

### Explore the Code
- Read the docstrings in each Python file
- See how authentication works in `auth.py`
- Understand the 4-stage workflow in `test_engine.py`
- Check API calls in `api_client.py`

### Customize It
- Add more test cases in `config.yaml`
- Modify max_workers for parallel execution
- Change target virtual service name
- Adjust timeout values

### Extend It
- Add new stages to the workflow
- Create new mock components
- Add database logging
- Integrate with CI/CD pipelines

---

## 📞 Need Help?

| Issue | Solution |
|-------|----------|
| Installation fails | See QUICKSTART.md |
| Credentials wrong | Check config.yaml format |
| VS not found | Run once to see available names |
| Timeout errors | Check internet connection |
| Need documentation | See README.md |
| Want examples | See CONFIG_EXAMPLES.md |

---

## ✅ You're All Set!

Everything is configured and ready. Just:

```bash
# 1. Update config.yaml with your credentials
# 2. Run the command below
python main.py
```

**That's all you need to do!**

The framework will handle everything else automatically.

---

**Status**: 🟢 READY TO RUN

**Time to Setup**: ~5 minutes

**Time to Run**: ~30 seconds

**Success Rate**: Should work on first try ✓

---

Happy testing! 🚀
