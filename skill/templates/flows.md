# Flows: [Product name]

<!-- Each flow has its own diagram, here and in prototype/flow.html. Always change both.
     Step numbers are permanent: spec.md points to them. A new step takes the next free number, a removed one is not reused.
     Every node carries its class, which gives it its color: person (what the user does), product (what the product does),
     decision, result, connection (level 5). -->

## Main flow

```mermaid
flowchart TD
  s1("1. The person does something"):::person --> s2["2. The product answers"]:::product
  s2 --> s3{"3. Is it what they needed?"}:::decision
  s3 -->|"Yes"| s4(["4. They get the result"]):::result
  s3 -->|"No"| s1
  classDef person fill:#DCEBFF,stroke:#2563EB,color:#172554
  classDef product fill:#EDE4FF,stroke:#7C3AED,color:#2E1065
  classDef decision fill:#FFF0C2,stroke:#D97706,color:#451A03
  classDef result fill:#D6F5E3,stroke:#15803D,color:#052E16
  classDef connection fill:#F4F4F5,stroke:#71717A,color:#3F3F46,stroke-dasharray:5 4
```

| Step | What happens | Goes in | Comes out | Screen |
|---|---|---|---|---|
| 1 | | | | `#screen` |

## [Feature or variant]

<!-- One section each, from level 3: its own diagram, the line below and the same table.
     A step that is already in another diagram keeps its number and its text. In the main flow, the step that leads here names this section. -->

```mermaid
flowchart TD
  s5("5. The person opens the feature"):::person --> s6(["6. They get its result"]):::result
  classDef person fill:#DCEBFF,stroke:#2563EB,color:#172554
  classDef product fill:#EDE4FF,stroke:#7C3AED,color:#2E1065
  classDef decision fill:#FFF0C2,stroke:#D97706,color:#451A03
  classDef result fill:#D6F5E3,stroke:#15803D,color:#052E16
  classDef connection fill:#F4F4F5,stroke:#71717A,color:#3F3F46,stroke-dasharray:5 4
```

Entered from: [step or screen]. Returns to: [step or screen]. Changes in the main flow: [none, or which screen].

| Step | What happens | Goes in | Comes out | Screen |
|---|---|---|---|---|
| 5 | | | | `#screen` |
