```markdown
---
name: Skill Guidance
overview: Start here when the repo is being shaped from a PRD, spec, or feature brief.
domain: requirements
sub_domain: planning
---

## Reusable Guidance

### Requirements-First Generation
- Extract domains, endpoints, flows, and constraints before creating implementation guidance.
- Keep the skill tree aligned to the product intent, then refine it as real code appears.

### Dynamic Pathing
- Use `{{project_root}}` and `{{skill_dir}}` placeholders instead of machine-specific paths.
- Keep references relative to the current `SKILL.md` file.

## How to
1. Read the latest requirements source.
2. List major implementation domains.
3. Create or update parent and child skills.
4. Refresh the manifest so agents can discover the tree.

## References
- [Backend Skill Guidance](../backend/SKILL.md)  
- [Frontend Skill Guidance](../frontend/SKILL.md)  
- [Roadmap Skill Guidance](../roadmap/SKILL.md)  
```