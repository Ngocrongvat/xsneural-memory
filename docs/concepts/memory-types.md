# Memory Types

XsNeuralMemory supports typed memories for better organization and automatic lifecycle management.

## Available Types

| Type | Description | Default Expiry | Use Case |
|------|-------------|----------------|----------|
| `fact` | Objective information | Never | API endpoints, configuration values |
| `decision` | Choices made | Never | Architectural decisions, tool choices |
| `preference` | User preferences | Never | Coding style, naming conventions |
| `todo` | Action items | 30 days | Tasks, reminders, follow-ups |
| `insight` | Learned patterns | Never | Debugging tricks, optimization tips |
| `context` | Situational info | 7 days | Meeting notes, temporary context |
| `instruction` | User guidelines | Never | Project rules, conventions |
| `error` | Error patterns | Never | Bug fixes, error solutions |
| `workflow` | Process patterns | Never | Deployment steps, review processes |
| `reference` | External references | Never | Documentation links, resources |

## Using Memory Types

### Explicit Type

```bash
xsnmem remember "We decided to use PostgreSQL" --type decision
xsnmem remember "API endpoint: /v2/users" --type fact
xsnmem remember "Review PR before merge" --type instruction
```

### Auto-Detection

XsNeuralMemory can detect types from content:

```bash
# Detected as TODO
xsnmem remember "TODO: fix the login bug"

# Detected as ERROR
xsnmem remember "ERROR: null pointer in auth module"

# Detected as DECISION
xsnmem remember "We chose FastAPI over Flask"
```

## Type-Specific Features

### fact

Facts are objective, verifiable information.

```bash
xsnmem remember "Database host is db.example.com" --type fact
xsnmem remember "Max file size is 10MB" --type fact
```

**Behavior:**

- Never expires
- High priority in retrieval for technical queries
- Good for configuration, endpoints, specifications

### decision

Architectural and strategic decisions.

```bash
xsnmem remember "DECISION: Use JWT for auth. REASON: Stateless, scales better." --type decision
```

**Best Practice:** Include rationale

```bash
xsnmem remember "DECISION: PostgreSQL over MongoDB. REASON: Strong consistency needed. ALTERNATIVE: Considered MongoDB for flexibility." --type decision
```

**Behavior:**

- Never expires
- Searchable by decision keywords
- Critical for understanding project history

### preference

User and team preferences.

```bash
xsnmem remember "User prefers tabs over spaces" --type preference
xsnmem remember "Team uses camelCase for JS" --type preference
```

**Behavior:**

- Never expires
- Lower activation weight (preferences are contextual)
- Used for personalization

### todo

Action items and tasks.

```bash
xsnmem todo "Fix the login bug"
xsnmem todo "Review PR #123" --priority 8
xsnmem todo "Deploy to production" --priority 10 --expires 1
```

**Behavior:**

- Expires in 30 days by default
- Supports priority 0-10
- Listed with `xsnmem list --type todo`

### insight

Learned patterns and tips.

```bash
xsnmem remember "Cache invalidation causes 90% of our bugs" --type insight
xsnmem remember "Always check for null before array access" --type insight
```

**Behavior:**

- Never expires
- High value for similar problem-solving
- Good for documenting "lessons learned"

### context

Temporary, situational information.

```bash
xsnmem remember "Currently working on auth module" --type context
xsnmem remember "Sprint 5 focus: performance" --type context --expires 14
```

**Behavior:**

- Expires in 7 days by default
- Lower retrieval priority for older queries
- Good for session-specific context

### instruction

Rules and guidelines.

```bash
xsnmem remember "Always run tests before committing" --type instruction
xsnmem remember "Use semantic commit messages" --type instruction
```

**Behavior:**

- Never expires
- High priority in retrieval
- Good for enforcing conventions

### error

Error patterns and solutions.

```bash
xsnmem remember "ERROR: 'Cannot read id of undefined'. SOLUTION: Add null check before user.id" --type error
```

**Best Practice:** Include both error and solution

```bash
xsnmem remember "ERROR: CORS blocked request. SOLUTION: Add origin to allowed list in cors.config.ts" --type error --tag cors --tag api
```

**Behavior:**

- Never expires
- Highly relevant for debugging queries
- Pairs well with tags for categorization

### workflow

Process documentation.

```bash
xsnmem remember "Deploy process: 1. Run tests 2. Build 3. Push to staging 4. Verify 5. Push to prod" --type workflow
```

**Behavior:**

- Never expires
- Good for recurring processes
- Can be broken into steps

### reference

External links and resources.

```bash
xsnmem remember "FastAPI docs: https://fastapi.tiangolo.com" --type reference
xsnmem remember "Design doc: notion.so/design-v2" --type reference
```

**Behavior:**

- Never expires
- Lower activation weight (supplementary info)
- Good for documentation links

## Priority System

All types support priority 0-10:

| Priority | Meaning | Use Case |
|----------|---------|----------|
| 0-2 | Low | Nice to have, minor notes |
| 3-4 | Below normal | Useful but not critical |
| 5 | Normal (default) | Standard importance |
| 6-7 | Above normal | Important items |
| 8-9 | High | Critical information |
| 10 | Critical | Must not forget |

```bash
xsnmem remember "API key rotation needed" --priority 9
xsnmem todo "Update dependencies" --priority 3
```

## Expiry

Set custom expiry in days:

```bash
xsnmem remember "Sprint goal" --type context --expires 14
xsnmem todo "Review before Friday" --expires 5
```

Check expired memories:

```bash
xsnmem list --expired
xsnmem cleanup --expired --dry-run
```

## Querying by Type

```bash
# List all TODOs
xsnmem list --type todo

# List high-priority decisions
xsnmem list --type decision --min-priority 7

# Get only facts about auth
xsnmem recall "auth configuration" --type fact
```

## Cleanup by Type

```bash
# Clean expired context
xsnmem cleanup --type context --expired

# Preview cleanup
xsnmem cleanup --type todo --expired --dry-run
```
