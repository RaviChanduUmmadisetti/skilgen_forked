```markdown
---
name: backend
domain: backend
sub_domain: platform
overview: Parent skill for server-side work, with an emphasis on scalable service boundaries.

---

# Skill Guidance for Backend Development

## Overview
This skill focuses on developing scalable backends, ensuring smooth service boundaries, and enhancing maintainability over time. It guides developers in structuring server-side applications effectively, which is essential for robust and efficient platforms.

## Key Principles
1. **Scalable Backend Structure**  
   - Keep handlers thin and push business logic into services or use-case modules.  
   - Separate transport, domain logic, and persistence to facilitate manageable growth.

2. **Endpoint Quality Gate**  
   - Ensure every new backend feature tests all affected endpoints.  
   - Cover success and failure paths for each touched route.

## How to Implement
1. Confirm the feature in the requirements skill.
2. Identify endpoints, services, data changes, and integrations relevant to the feature.
3. Implement the smallest backend slice that satisfies the given requirement.
4. Add endpoint coverage before marking the feature complete.

## Code and Structure Checks
- Perform checks for changes within the following directories:
  - `{{project_root}}/backend/`
  - `{{project_root}}/server/`
  - `{{project_root}}/api/`

## References
- [Requirements Skill](../requirements/SKILL.md)
- [API Skill](./api/SKILL.md)
- [Testing Skill](./testing/SKILL.md)
- [Routes Skill](./routes/SKILL.md)
- [Services Skill](./services/SKILL.md)
- [Roadmap Skill](../roadmap/SKILL.md)
```