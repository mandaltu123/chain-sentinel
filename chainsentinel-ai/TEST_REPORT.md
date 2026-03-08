# ChainSentinel AI - Test Report

## Project Information
- Project: ChainSentinel AI
- Date:
- Tester:
- Environment: macOS, Python 3.11, FastAPI, Web3.py
- RPC: https://bsc-dataseed.binance.org
- Port: 8010

## Test Summary
- Status: ✅ Pass / ⚠️ Partial / ❌ Fail
- Notes:

## Tests Performed
### 1) Health Check
**Command**
```bash
curl http://localhost:8010/health
```
**Expected**
- Status `200`
- JSON contains `{"status":"ok"}`

**Result**
- Status:
- Response:

### 2) Alerts Endpoint
**Command**
```bash
curl http://localhost:8010/alerts
```
**Expected**
- Status `200`
- JSON array (may be empty)

**Result**
- Status:
- Response:

### 3) Synthetic Bytecode Analysis (Offline)
**Command**
```bash
curl -X POST http://localhost:8010/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "bytecode": "0x6000604052348015600f57600080fd5b506040516020806101238339810180604052810190808051820192919050505b806000819055505b6000819055507f6d696e746f776e6572000000000000000000000000000000000000000000000060009054906101000a900473ffffffffffffffffffffffffffffffffffffffff16ff"
  }'
```
**Expected**
- Status `200`
- JSON includes `riskScore`, `riskLevel`, and `issues`

**Result**
- Status:
- Response:

### 4) Real Contract Analysis (BNB Chain)
**Command**
```bash
curl http://localhost:8010/contract/0xREAL_CONTRACT_ADDRESS
```
**Expected**
- Status `200` if address is a contract
- JSON includes `riskScore`, `riskLevel`, and `issues`

**Result**
- Address tested:
- Status:
- Response:

### 5) OpenAPI Check
**Command**
```bash
curl http://localhost:8010/openapi.json
```
**Expected**
- Status `200`
- `paths` include `/alerts`, `/contract/{address}`, `/analyze`

**Result**
- Status:
- Response:

### 6) Dashboard Visibility
**Steps**
1. Start backend: `uvicorn backend.main:app --reload --port 8010`
2. (Optional) Run listener: `python -m backend.block_listener`
3. Open `http://localhost:8010/`

**Expected**
- Dashboard loads
- Alerts appear once the listener detects deployments

**Result**
- Observations:

### 7) Dashboard Seed (Immediate Demo)
**Command**
```bash
curl -X POST "http://localhost:8010/analyze?store=true" \
  -H "Content-Type: application/json" \
  -d '{
    "bytecode": "0x6000604052348015600f57600080fd5b506040516020806101238339810180604052810190808051820192919050505b806000819055505b6000819055507f6d696e746f776e6572000000000000000000000000000000000000000000000060009054906101000a900473ffffffffffffffffffffffffffffffffffffffff16ff"
  }'
```
**Expected**
- Status `200`
- Alert saved; dashboard shows entry on refresh

**Result**
- Status:
- Response:

## Conclusion
ChainSentinel AI backend and dashboard tested. API endpoints respond as expected, and analysis results are returned for both synthetic and real contract inputs.
