# Schedule efficiency reviews

Automated reviews are off by default. First ask whether the user wants them enabled on this machine or account; a decline ends setup. If the user opts in, use a recurring task for the reminder and report, not for silently changing policy. Every run should collect approved metadata, compare prior periods, recommend adjustments, and stop before applying them.

## Choose one report owner

If the collector can inspect both Codex and Claude metadata, schedule one weekly report—not one in each product. Duplicate schedules consume allowance, create conflicting recommendations, and make trend history harder to interpret.

Recommended order:

1. Use the desktop ecosystem that can access the required local history.
2. Use a cloud routine only when the inputs are already in an approved remote repository or connector.
3. Use an operating-system or CI scheduler only when neither native scheduler fits.

Store the approved task prompt in the private profile repository so every computer can recreate the task after a fresh opt-in. Do not sync scheduler databases or credentials through Git.

## Codex / ChatGPT desktop

ChatGPT Scheduled tasks can run recurring work in the background. Desktop tasks can work with local projects, but the computer must be on, the app must be running, and the folder must remain available. The CLI and IDE extension can prepare and test prompts but do not provide the Scheduled management interface.

After explicit opt-in, create the task in ChatGPT desktop or web:

1. Test the complete report prompt in a normal task.
2. Ask to create a weekly scheduled task.
3. Select the local profile repository when local history is required.
4. Review the resolved time zone, model, reasoning level, permissions, working directory, and complete prompt.
5. Approve creation only after that preview.
6. Review the first few runs and pause the task if it is noisy or duplicative.

Official reference: [OpenAI Scheduled tasks](https://learn.chatgpt.com/docs/automations).

## Claude Code

Claude offers three distinct scheduling modes:

- **Desktop local task:** persistent and able to access local files; the computer must be awake and Claude Desktop open.
- **Cloud Routine:** persistent on Anthropic-managed infrastructure; it uses fresh repository clones and configured connectors rather than arbitrary local files. Runs are autonomous, so scope repositories, network access, environment variables, and connectors narrowly.
- **`/loop`:** session-scoped polling. It requires a running session and recurring loops expire after seven days, so it is not the right owner for a durable Monday review.

After explicit opt-in, for a local weekly review, open **Routines**, choose **New routine**, then **Local**. For a cloud review, create a Routine at `claude.ai/code/routines` or use `/schedule` in a current Claude Code CLI. Preview the prompt and access scope before saving.

Official references: [Claude Desktop scheduled tasks](https://code.claude.com/docs/en/desktop-scheduled-tasks), [Claude cloud Routines](https://code.claude.com/docs/en/web-scheduled-tasks), and [Claude session scheduling](https://code.claude.com/docs/en/scheduled-tasks).

## Safe weekly prompt contract

The saved prompt should require the task to:

- read the local consent file before inspecting history;
- default to metadata only and keep raw history local;
- anonymize task, customer, repository, and project names;
- compare the latest seven days with prior snapshots;
- add an eight-week review on the first weekly run of a month;
- add a thirteen-week structural review on the first weekly run of a quarter;
- separate observations, inferences, and recommendations;
- write a local report and return a short summary;
- never change policy, profiles, skills, schedules, permissions, thresholds, or project files;
- ask the user before applying any recommendation.

## Deploy on another computer

1. Clone the private profile and its public submodule.
2. Run the installer in preview mode, then approve the installation.
3. Run the stored scheduling prompt in the chosen ecosystem; it asks for a fresh opt-in first.
4. Confirm the local paths, time zone, and data consent on that computer.
5. Disable any older or duplicate report task.

Schedules are machine- or account-specific state. The repository carries the reproducible prompt and policy; the user explicitly creates the live schedule on each intended system.

## First-run checklist

- The task reports its exact date range and data sources.
- No conversation content is read without separate consent.
- No recommendations are applied automatically.
- The output path is local and excluded from Git.
- One scheduler owns the report.
- Automated reviews remain disabled until the user explicitly opts in on this machine or account.
- Missed or failed runs are visible and do not trigger retry loops.
