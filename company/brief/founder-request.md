I recommend building an AI product launch studio. It is technology-focused, supports heavy AI usage, and produces clear deliverables for a GitHub repository.

# Project: One-Person AI Product Launch Company

## Objective

Build and demonstrate a “one-person company” in which the founder communicates only with a coordinator agent, while a team of specialized AI agents collaborates to launch a fictional technology product.

The company will create a complete launch package for an AI-powered productivity application targeting adults ages 18–45.

The project must demonstrate that a coordinated multi-agent team can produce a better result than one AI receiving the entire assignment in a single prompt.

## Scenario

Create a fictional product called **FocusFlow**, an AI productivity application that helps users organize tasks, prioritize work, reduce distraction, and maintain sustainable work habits.

Target audience:

- Adults ages 18–45
- Students, knowledge workers, freelancers, and early-stage entrepreneurs
- People who use digital productivity tools but struggle with prioritization, consistency, or information overload

The team’s assignment is to prepare FocusFlow for a product launch.

## Final Deliverables

The AI company must produce a GitHub repository containing:

1. A product and market research report
2. A target-customer and positioning brief
3. A launch strategy
4. A marketing campaign
5. Sample launch content
6. A basic product or landing-page concept
7. A quality-review report
8. A revised final launch package
9. A baseline result produced by one AI using a single prompt
10. A comparison between the multi-agent result and the single-AI result
11. Documentation explaining how the Herdr workflow was implemented

The repository should be organized clearly so that another person can understand the company structure, run the workflow, and inspect every agent’s contribution.

Suggested structure:

```text
focusflow-ai-company/
├── README.md
├── company/
│   ├── coordinator-instructions.md
│   ├── roles/
│   │   ├── researcher-instructions.md
│   │   ├── strategist-instructions.md
│   │   ├── marketer-instructions.md
│   │   ├── builder-instructions.md
│   │   └── reviewer-instructions.md
│   ├── tasks/
│   ├── outputs/
│   ├── reviews/
│   └── final/
├── baseline/
│   ├── single-ai-prompt.md
│   └── single-ai-result.md
├── comparison/
│   └── multi-agent-vs-single-ai.md
└── demo/
    └── workflow-notes.md
```

## Required Agent Team

Use at least five agents, including one coordinator and one reviewer.

### 1. Coordinator / Product Manager

The coordinator is the only agent that receives instructions directly from the founder.

Responsibilities:

- Receive the founder’s request
- Break the assignment into smaller tasks
- Create one task file for each specialist
- Assign deadlines or completion requirements
- Monitor task completion
- Read completed deliverables
- Send work to the reviewer
- Create revision tasks when problems are identified
- Combine approved work into the final launch package
- Communicate the final result to the founder

Inputs:

- Founder’s product-launch request
- Agent role instructions
- Completed specialist deliverables
- Reviewer feedback

Outputs:

- Task files
- Workflow status
- Revision requests
- Final integrated launch package

Quality bar:

- Tasks are specific and non-overlapping
- Every task has clear inputs, outputs, and acceptance criteria
- No specialist work is manually copied between agents
- The final package is consistent and complete

### 2. Market Researcher

Responsibilities:

- Define the likely market for FocusFlow
- Identify user needs and pain points
- Analyze competing productivity and AI tools
- Identify market opportunities and risks
- Provide evidence-based assumptions

Inputs:

- Product description
- Target audience
- Research assignment from the coordinator

Outputs:

- `market-research.md`
- Competitor comparison
- User pain points
- Market assumptions
- Opportunity and risk summary

Quality bar:

- Clearly separates facts from assumptions
- Avoids unsupported claims
- Connects research findings to product decisions
- Uses concise, decision-relevant analysis

### 3. Product Strategist

Responsibilities:

- Define FocusFlow’s value proposition
- Identify the primary customer segment
- Create user personas
- Develop product positioning
- Recommend core features and differentiators
- Define success metrics

Inputs:

- Product description
- Market researcher’s deliverable
- Coordinator’s task file

Outputs:

- `product-strategy.md`
- Personas
- Positioning statement
- Value proposition
- Feature priorities
- Success metrics

Quality bar:

- Strategy is specific to the target users
- Features address real user problems
- Positioning is clearly differentiated
- Recommendations are practical for an early-stage product

### 4. Growth Marketer / Content Lead

Responsibilities:

- Develop the launch strategy
- Define campaign goals and channels
- Create a launch timeline
- Write sample messaging
- Produce sample social posts, email copy, and landing-page copy
- Recommend experiments and metrics

Inputs:

- Market research
- Product strategy
- Coordinator’s task file

Outputs:

- `launch-marketing-plan.md`
- Campaign concept
- Channel strategy
- Launch timeline
- Three social posts
- One launch email
- Landing-page headline and call to action
- Measurement plan

Quality bar:

- Messaging is consistent with the product strategy
- Content is appropriate for adults ages 18–45
- Campaign recommendations are actionable
- Claims are realistic and not misleading

### 5. Product Builder / UX Designer

Responsibilities:

- Design a simple product or landing-page concept
- Describe the user experience
- Create a basic wireframe, interface specification, or working prototype
- Explain how the design supports the product strategy
- Document technical assumptions

Inputs:

- Product strategy
- Marketing requirements
- Coordinator’s task file

Outputs:

- `product-concept.md`
- User flow
- Interface or landing-page specification
- Optional HTML/CSS/JavaScript prototype
- Technical assumptions

Quality bar:

- The concept is understandable without additional explanation
- The experience supports the target users
- Design decisions connect to user needs
- The deliverable is realistic for a small startup

### 6. Reviewer / Quality Analyst

Responsibilities:

- Review all specialist deliverables
- Identify contradictions, unsupported claims, missing information, and weak recommendations
- Check consistency across research, strategy, marketing, and product design
- Rank issues by severity
- Recommend concrete revisions

Inputs:

- All completed specialist outputs
- Project requirements
- Coordinator’s review task

Outputs:

- `quality-review.md`
- Issue list
- Severity ratings
- Required revisions
- Approval or rejection recommendation

Quality bar:

- Reviews the work critically rather than summarizing it
- Identifies specific problems
- Provides actionable corrections
- Verifies that all project requirements are satisfied

## Herdr Requirements

Use Herdr to run every agent in its own terminal within one shared workspace.

The project must demonstrate:

- Separate terminal sessions for each agent
- At least two different AI tools, such as Codex and Claude Code
- Shared access to the same GitHub project workspace
- Agents reading task files rather than receiving manually copied instructions
- Agents saving deliverables into the shared output folders
- Agents marking tasks as complete
- The coordinator tracking the workflow through files or status updates

If Codex is used as one tool, configure at least one other available AI coding tool through Herdr. Document which tool ran each agent.

## Task Handoff Workflow

The workflow must follow this sequence:

1. The founder gives the launch assignment only to the coordinator.
2. The coordinator creates task files for the researcher, strategist, marketer, and builder.
3. Each specialist reads its own instruction file and task file.
4. Each specialist saves its deliverable to the shared output directory.
5. Each specialist marks its task as complete.
6. The coordinator reads the completed deliverables.
7. The coordinator creates a review task for the reviewer.
8. The reviewer evaluates the work and writes a quality-review report.
9. The coordinator creates revision tasks based on the review.
10. At least one specialist improves its work.
11. The coordinator integrates the approved deliverables.
12. The coordinator produces the final launch package and project summary.

No work should be copied manually from one agent’s response into another agent’s prompt. Agents should communicate through shared files, task files, output folders, and status markers.

Suggested task-file format:

```markdown
# Task: Market Research

## Assigned role
Market Researcher

## Objective
Analyze the target market and competitors for FocusFlow.

## Inputs
- Product description
- Target audience
- Project requirements

## Required outputs
- Market overview
- User pain points
- Competitor comparison
- Opportunities and risks

## Acceptance criteria
- Facts and assumptions are clearly separated
- Recommendations are relevant to FocusFlow
- File is saved to company/outputs/market-research.md

## Status
Not started
```

## Review and Revision Requirement

The reviewer must find at least one meaningful improvement opportunity.

Examples:

- The target audience is too broad
- The product positioning is not differentiated
- Marketing claims are unsupported
- The launch plan lacks measurable goals
- The proposed features are unrealistic
- The product concept conflicts with the marketing strategy

The coordinator must create a revision task, and at least one agent must update its original deliverable.

The repository must preserve:

- The original deliverable
- The reviewer’s feedback
- The revision task
- The revised deliverable
- A short explanation of what changed

## Single-AI Baseline

Run the same FocusFlow launch assignment using one AI agent and one prompt.

The baseline prompt should ask the AI to produce the complete launch package without specialized roles, task handoffs, or review cycles.

Save:

- The exact baseline prompt
- The baseline AI result
- Notes about the model and tool used
- The date of the baseline run

Do not give the baseline AI access to the multi-agent team’s final outputs.

## Comparison

Create `comparison/multi-agent-vs-single-ai.md`.

Compare both approaches using the following criteria:

| Criterion | Single AI | Multi-Agent Team |
|---|---|---|
| Research depth |  |  |
| Strategic clarity |  |  |
| Marketing quality |  |  |
| Product feasibility |  |  |
| Consistency |  |  |
| Error detection |  |  |
| Revision quality |  |  |
| Time and complexity |  |  |

The comparison must explain:

- What the multi-agent team did better
- What the single AI did better, if anything
- Whether the coordination overhead was worthwhile
- Which tasks benefit most from multiple agents
- Which tasks could reasonably be handled by one AI
- Whether the reviewer improved the final result
- What limitations remained in the multi-agent workflow

## README Requirements

The README must include:

1. Project overview
2. Company scenario
3. Agent roles
4. Herdr setup
5. AI tools used
6. Shared-workspace design
7. Task handoff process
8. Review and revision process
9. How to reproduce the workflow
10. Final deliverables
11. Baseline methodology
12. Comparison findings
13. Limitations and lessons learned

## Definition of Done

The project is complete only when:

- At least four specialist roles exist
- Every role has an instruction file containing its job, inputs, outputs, and quality bar
- A coordinator is the only agent communicating with the founder
- Every agent runs in its own Herdr terminal
- At least two different AI tools are used
- Agents communicate through shared files
- The coordinator creates task files
- Specialists save outputs and mark tasks complete
- A reviewer evaluates the work
- At least one deliverable is revised
- A single-AI baseline is created
- The baseline and multi-agent results are compared
- The GitHub repository documents the complete workflow
- The final result is understandable and reproducible by another person

## Recommended Demonstration

For the final demonstration, show:

1. The founder’s original request to the coordinator
2. The coordinator creating task files
3. Separate Herdr terminals running the agents
4. Specialist outputs appearing in the shared workspace
5. The reviewer identifying problems
6. A specialist revising its work
7. The coordinator producing the final package
8. The single-AI baseline
9. The comparison document
10. The final GitHub repository