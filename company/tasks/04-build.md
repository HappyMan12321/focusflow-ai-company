# 04 · Build

## Owner

Product Builder / UX Designer

## Scope

Translate the strategy and campaign into a landing-page concept and a small working demo.

FocusFlow is a fictional AI productivity app that helps users organize tasks, prioritize work, reduce distraction, and maintain sustainable work habits. The agreed audience is adults ages 18–45 across students, knowledge workers, freelancers, and early-stage entrepreneurs who use digital productivity tools and struggle with prioritization, consistency, or information overload. The first pilot cohort is drawn from this audience.

## Inputs

Read this assignment and each linked input.

- [roles/builder-instructions.md](../roles/builder-instructions.md)
- [brief/founder-request.md](../brief/founder-request.md)
- [../demo/task-protocol.md](../../demo/task-protocol.md)
- [outputs/market-research.md](../outputs/market-research.md)
- [outputs/product-strategy.md](../outputs/product-strategy.md)
- [outputs/launch-marketing-plan.md](../outputs/launch-marketing-plan.md)
- [outputs/launch-content.md](../outputs/launch-content.md)

## Prerequisite completions

Open the prerequisite completion markers and read the corresponding output files before starting.

- [status/01-research.json](../status/01-research.json)
- [status/02-strategy.json](../status/02-strategy.json)
- [status/03-marketing.json](../status/03-marketing.json)

## Required outputs

- [outputs/product-concept.md](../outputs/product-concept.md)
- [outputs/prototype/index.html](../outputs/prototype/index.html)

## Acceptance criteria

- In the concept file, document the user flow, interface specification or wireframe, copy requirements, empty and error states, and technical assumptions. Explain how design decisions support the selected cohort and campaign.
- Make the static landing concept responsive and accessible, with no dependencies or external calls. It must open directly in a browser and include a clearly labeled, usable sample interaction with simulated behavior identified in the UI.
- Align the page copy, CTA, availability, and data handling with the strategy and launch content.

## Completion condition

Write and inspect every required output against the acceptance criteria. From the repository root, run the [completion script](../../scripts/mark-complete.py) after all required files are ready.

```sh
python3 scripts/mark-complete.py 04-build company/outputs/product-concept.md company/outputs/prototype/index.html
```

## Status

See the [completion marker](../status/04-build.json) and [workflow status](../workflow-status.md).
