# Build TalenLabs clients

The GitHub skill, the website CLI, the website Agent download and five WorkBuddy archives share [scripts/cli.mjs](../scripts/cli.mjs). Change that file to update request routing, account selection, budget checks and result handling. The service returns the actual prices and available points. The client cannot grant credits. Keep customer guidance in [billing.md](../references/billing.md) and [website.md](../references/website.md).

From the repository root use Node.js 18.12+ and Python 3.9+.

```sh
node --test tests/*.test.mjs
python3 -B -m unittest discover -s tooling
python3 -B tooling/build_skills.py dist/workbuddy
python3 -B tooling/build_site.py tooling/agent . dist/agent
```

Use a new or empty output directory for the website build. The tests exercise local HTTP fixtures and offline ZIPs. They require no API key. WorkBuddy uses the discovery metadata in the templates. Its TalenLabs package takes the instructions from the root skill. The four specialized workflows keep their own task instructions. Bump the template version before releasing a marketplace update.

Never put local settings, session files, API keys or user exports in a release. Each build uses an explicit file list. The latest [release assets](https://github.com/Talen-Labs/talen-api-skill/releases/latest) include SHA-256 hashes. Installed copies update when the user updates the repository, imports a newer ZIP, or receives a reviewed marketplace update.
