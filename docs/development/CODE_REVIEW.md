# Code Review Guidelines

## Review Checklist

### 🔍 Code Quality
- [ ] **Readability:** Clear variable names, consistent formatting
- [ ] **Complexity:** Functions under 50 lines, cyclomatic complexity < 10
- [ ] **DRY Principle:** No duplicate logic, proper abstractions
- [ ] **SOLID Principles:** Single responsibility, dependency inversion
- [ ] **Error Handling:** Proper exception handling, graceful failures

### 🚀 Performance
- [ ] **Algorithmic Complexity:** Optimal time/space complexity
- [ ] **Database Queries:** Proper indexing, no N+1 queries
- [ ] **Caching:** Appropriate caching strategies
- [ ] **Memory Usage:** No memory leaks, efficient data structures
- [ ] **Async Operations:** Non-blocking I/O where applicable

### 🔐 Security
- [ ] **Input Validation:** Sanitized inputs, SQL injection prevention
- [ ] **Authentication:** Proper auth checks, token validation
- [ ] **Authorization:** Role-based access control
- [ ] **Data Exposure:** No sensitive data in logs or responses
- [ ] **Dependencies:** Updated packages, vulnerability scans

### 🧪 Testing
- [ ] **Unit Tests:** > 80% coverage, edge cases covered
- [ ] **Integration Tests:** API contracts, database interactions
- [ ] **Mocking:** External dependencies properly mocked
- [ ] **Test Quality:** Tests are readable and maintainable
- [ ] **CI/CD:** Tests pass in pipeline

### 📚 Documentation
- [ ] **Code Comments:** Complex logic explained
- [ ] **API Documentation:** OpenAPI/Swagger specs updated
- [ ] **README Updates:** Setup instructions current
- [ ] **Changelog:** Breaking changes documented

## Review Process

### 1. Automated Checks (Pre-Review)
```bash
# Code Quality
flake8 . --max-line-length=88
black . --check
mypy .

# Security
bandit -r .
safety check

# Tests
pytest --cov=src --cov-report=html
```

### 2. Manual Review Focus Areas
- **Architecture Impact:** Does this change affect system design?
- **Performance Implications:** Could this impact latency/throughput?
- **Maintainability:** Will this be easy to debug and extend?
- **Business Logic:** Does the implementation match requirements?

### 3. AI/ML Specific Reviews
- [ ] **Model Validation:** Proper metrics and evaluation
- [ ] **Data Handling:** Preprocessing, feature engineering quality
- [ ] **Reproducibility:** Seeds set, experiments tracked
- [ ] **Resource Usage:** Memory and compute efficiency
- [ ] **Monitoring:** Model drift detection, performance tracking

## Reviewer Guidelines

### What to Look For
1. **Correctness:** Does it solve the right problem?
2. **Maintainability:** Can someone else understand and modify this?
3. **Performance:** Will this scale under load?
4. **Security:** Are there any vulnerabilities introduced?

### How to Give Feedback
- **Be Constructive:** Suggest improvements, don't just point out problems
- **Explain Why:** Context helps authors learn
- **Pick Your Battles:** Focus on high-impact issues
- **Appreciate Good Code:** Positive reinforcement matters

### Review Urgency
- **🔴 Hotfixes:** < 2 hours response time
- **🟡 Features:** < 24 hours response time  
- **🟢 Refactoring:** < 48 hours response time