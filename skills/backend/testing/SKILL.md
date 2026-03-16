```markdown
---
name: backend-testing
domain: backend
sub_domain: testing
overview: Verification rules for backend work, especially endpoint coverage.
---

## Skill Guidance for Backend Testing

### Overview
This document outlines the verification rules and methodologies essential for backend work, focusing particularly on ensuring endpoint coverage. Proper adherence to these guidelines will enhance the robustness of the backend systems and improve overall application reliability.

### Key Principles

1. **Endpoint-first Verification**  
   - Build a checklist from changed routes, not only changed files.  
   - Test both happy paths and failure modes for each impacted endpoint.

### How to Implement Testing

- **Enumerate Every Endpoint**  
  Identify and document every endpoint touched by the feature. This ensures that no endpoint is overlooked in the testing process.

- **Add or Update Tests**  
  For each endpoint, either create new tests or update existing ones to cover both success and failure cases. This promotes thorough testing of all scenarios.

- **Run Relevant Test Suites**  
  Execute the relevant test suite before closing the work. This final check helps catch any issues that may have been missed during initial testing.

### Check Locations
Ensure that relevant tests are located in the following paths:

- `{{project_root}}/tests/`
- `{{project_root}}/backend/tests/`
- `{{project_root}}/server/tests/`

### References
- [General Skill Guidance](../SKILL.md)
- [API Testing Guide](../api/SKILL.md)
- [Routing Standards](../routes/SKILL.md)
- [Service Testing Protocols](../services/SKILL.md)
```