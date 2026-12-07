# AutoInternship for ChatGPT

Find internships, prepare a truthful tailored resume for each posting, fill supported application forms, and keep a record of every application.

Adapted from [pqthangv/AutoInternshipClaude](https://github.com/pqthangv/AutoInternshipClaude), with the original scripts and extension retained. See [UPSTREAM.md](UPSTREAM.md) and [LICENSE](LICENSE).

## Use it in ChatGPT

This repository contains two native skills and a portable plugin manifest. **Connecting the GitHub repo alone does not install them.** In ChatGPT Work with personal skill support, ask:

> Install the internship-application and internship-tracker skills from https://github.com/krishs-23/AutoInternshipChatGPT. They are under skills/. Keep my resume and application data private and outside the code repo.

Once installation is confirmed, type `@` to select **Internship Applications** or **Internship Tracker**. If the new entries are not visible, refresh the Skills page or open a new conversation.

If your ChatGPT workspace supports custom plugin import, the repository root is also a skills-only plugin package (`plugin.json` plus `skills/`). Import/install it using your workspace's supported plugin flow. This does not require an OpenAI API key, a Claude subscription, or an external application server. Product access and available tools still depend on your ChatGPT plan, workspace and session.

Examples:

> Find summer internships that fit my profile. Include borderline class-year matches, but explain the mismatch.

> Prepare the next three applications. Tailor my resume, fill what you can, and stop before submitting.

> I submitted Example Labs. Update the tracker and show my next deadlines.

> Show the exact resume and answers I sent to Example Labs.

The skills can prepare documents without browser control. Actual form filling needs browser tools, and uploads need a supported file-transfer route. A cloud browser does not share your local extension or sign-in sessions. The workflow reports missing capabilities and leaves a specific next step instead of claiming completion.

## One-time job-search setup

Keep a separate private job-search folder or use ChatGPT's durable file storage for:

| File | Purpose |
|---|---|
| `resume/` | Master LaTeX source/project, or a Word `.docx` resume |
| `profile.json` | Standard answers; start from the blank [template](skills/internship-application/references/profile-template.json) or extension backup |
| `jobs.txt` | Optional posting URLs, one per line |
| `transcript.pdf` | Optional actual transcript |

The assistant creates `Applications/` and `tracker.xlsx` as work is completed. Each application gets the posting, tailored resume and source, cover letter where applicable, tailoring notes, and a record of entered answers. Keep these files outside this source repo. Blank templates are included; no personal resume or profile is bundled.

The master resume is preserved. The assistant asks only for missing facts, including availability and any unanswered work-authorization questions. Optional demographic answers are never inferred.

## What is included

| Component | Purpose |
|---|---|
| [internship-application](skills/internship-application/) | Search SimplifyJobs, speedyapply and vanshb03; deduplicate; read postings; tailor/check resumes and letters; fill forms |
| [internship-tracker](skills/internship-tracker/) | Status updates, deadlines, interview preparation and records of what was submitted |
| [autointernship](autointernship/) | Optional browser extension for repetitive fields, with exact graduation-date matching |
| `plugin.json` | Portable skills-only plugin package |
| `.agents/skills/` | Local Codex skill discovery links |

The top-level `internship-application` and `internship-tracker` paths are compatibility links. The actual, self-contained distributable folders are under `skills/`.

## Optional browser extension

This fork is **not published in the Chrome Web Store**. To use its fixes, load the `autointernship` directory unpacked in Chrome or Edge. See [installation instructions](autointernship/README.md). Opera has not been verified.

Save your profile once. On supported forms, **Fill with AutoInternship** fills predictable fields and displays what remains. The on-page button deliberately leaves the tailored resume upload to you or the assistant. The popup/shortcut may attach the stored resume, so check which version is attached.

The extension does not call an AI API or submit applications. It does not add browser tools to ChatGPT. It works only in the browser where it is installed, and should be used only when that browser is the one you asked the assistant to control.

## Local Codex setup

Clone this repo and open Codex in it. The `.agents/skills/` links expose both skills for local discovery. Use `$internship-application` or `$internship-tracker`. For use outside this repo, ask Codex's skill installer to install the two folders under `skills/`.

Install the Python dependencies in a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1` instead. Python 3.10+ is required. For LaTeX-to-PDF builds, install Tectonic, pdflatex or xelatex separately; Poppler improves PDF inspection. Word conversion depends on the document tools available in your session. If a PDF cannot be built, the workflow saves source and marks the upload as pending.

Direct examples, from the repository root:

```bash
python skills/internship-application/scripts/find_internships.py --folder /absolute/path/to/job-search --category software
python skills/internship-application/scripts/fetch_posting.py 'https://employer.example/job' --out-dir /absolute/path/to/scratch-postings --profile /absolute/path/to/job-search/profile.json
python skills/internship-tracker/scripts/tracker.py summary /absolute/path/to/job-search/tracker.xlsx
```

The example employer URL is a placeholder. Real source lists and employer sites require network access; blocked downloads fall back to available connectors/search/browser access. These scripts do not run an autonomous AI agent by themselves.

## Modes and accuracy

- **Review:** prepare documents and fill supported fields; stop before submission.
- **Fill all:** complete supported fields and resolve missing answers; host-required agreement approvals still apply.
- **Submit:** send the specifically authorized applications after checking facts, files and required approvals. Record Submitted only after confirmation.

No invented experience, skill ratings, referral sources, graduation dates or demographic answers. Borderline opportunities can stay in the queue with a visible explanation. Mandatory conflicts are not silently treated as eligible. Assessments and coding interviews remain the applicant's work.

The inherited queue favors recognizable companies and respects application limits. That ordering is not a fit score. Tell the assistant if you want a different priority. Daily scans require a separately requested schedule; installation does not start background tasks.

## Tests

```bash
python -m unittest discover -s tests -v
node --test tests/extension.test.cjs
python -m compileall -q skills
```

The offline suite covers graduation matching, eligibility review, tracker updates/deduplication, spreadsheet text safety and package paths. It does not establish that every live application site, upload flow or browser works. Employer forms change frequently.

Official format references: [skills](https://learn.chatgpt.com/docs/build-skills), [plugin packaging](https://developers.openai.com/plugins/build/plugins).
