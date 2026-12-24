#!/usr/bin/env python3
"""Preview or apply public About descriptions, website links and topics for @theponytailguy.

Run with Python 3.9 or later. The default preview is offline.
Run with --apply after signing in to GitHub CLI as the repository owner.
Add --include-forks to include the two public forks. Their upstreams stay untouched.
Use --only qprompter to select one project. You can repeat --only.

This script calls the installed GitHub CLI. It never changes visibility, code,
branch settings, workflows, releases or permissions. It preserves existing
topics and skips repositories with unexpected description or website edits.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys

OWNER = 'theponytailguy'
PLAN = json.loads(r'''
[
  {
    "repo": "qprompter",
    "id": 1283969266,
    "original": "Qprompter is a extension that lets you build an ordered prompt queue and fire it automatically into any AI chat — with smart delays, image mode, template libraries, and three-layer background execution.",
    "homepage": null,
    "description": "Queue prompts for ChatGPT, Claude and Gemini in Chrome. Run separate queues per tab, wait for replies and reuse 100 prompt templates.",
    "website": "https://qprompter-page.vercel.app/",
    "topics": [
      "chrome-extension",
      "manifest-v3",
      "chatgpt",
      "claude",
      "gemini",
      "prompt-engineering",
      "prompt-templates",
      "ai-automation",
      "productivity",
      "javascript"
    ],
    "fork": false
  },
  {
    "repo": "Jarvistark",
    "id": 1465183561,
    "original": "A Codex plugin that turns app ideas into reviewed plans, executable tasks, and verified builds.",
    "homepage": null,
    "description": "Spec-driven development for Codex, Claude Code and Cursor. Turn feature requests into reviewable plans, tasks and tests with 7 agents and 12 skills.",
    "website": "https://theponytailguy.github.io/Jarvistark/",
    "topics": [
      "spec-driven-development",
      "codex",
      "codex-plugin",
      "claude-code",
      "claude-code-plugin",
      "cursor",
      "ai-agents",
      "agent-skills",
      "developer-tools",
      "typescript"
    ],
    "fork": false
  },
  {
    "repo": "sparrowSQL",
    "id": 1433094411,
    "original": "SparrowSQL 🐦 is an interactive SQL learning platform featuring guided practice, a live SQL playground, query execution, database schema exploration, and an interactive sparrow tutor.",
    "homepage": null,
    "description": "Learn SQL in your browser with interactive lessons, quizzes and a SQLite playground. Run queries locally with sql.js and WebAssembly.",
    "website": null,
    "topics": [
      "learn-sql",
      "sql",
      "sqlite",
      "sql-playground",
      "sql-tutorial",
      "sql-js",
      "webassembly",
      "interactive-learning",
      "react",
      "typescript"
    ],
    "fork": false
  },
  {
    "repo": "blink-recall-downloads",
    "id": 1480870329,
    "original": "Official APK downloads, checksums, installation help, and privacy information for Blink Recall.",
    "homepage": null,
    "description": "Offline active recall timer and stopwatch for Android 8+. Try a study exercise, see the floating widget and download the signed beta APK.",
    "website": "https://theponytailguy.github.io/blink-recall-downloads/",
    "topics": [
      "android",
      "active-recall",
      "study-timer",
      "stopwatch",
      "countdown-timer",
      "study-tools",
      "offline-first",
      "android-apk",
      "productivity"
    ],
    "fork": false
  },
  {
    "repo": "DSpro",
    "id": 1362123556,
    "original": "Introduction and Future Scope in Data Science",
    "homepage": "https://dspro.vercel.app",
    "description": "Compare seven data science career paths in an interactive guide for students. Explore daily tasks, skills and tools for analysts, engineers and scientists.",
    "website": "https://dspro.vercel.app",
    "topics": [
      "data-science",
      "data-analytics",
      "career-guidance",
      "machine-learning",
      "data-engineering",
      "education",
      "react",
      "threejs",
      "typescript"
    ],
    "fork": false
  },
  {
    "repo": "3dbook",
    "id": 1433085152,
    "original": "A minimal, tactile digital reading platform that turns permitted PDF monographs and embedded 3D flipbooks into an immersive, physical page-turning experience.",
    "homepage": "https://3dbook-murex.vercel.app",
    "description": "Read six illustrated books with 3D page turns, fullscreen reading and local bookmarks. Built with Next.js, Three.js and TypeScript.",
    "website": "https://3dbook-murex.vercel.app",
    "topics": [
      "book-reader",
      "digital-library",
      "flipbook",
      "page-flip",
      "threejs",
      "webgl",
      "nextjs",
      "react",
      "typescript"
    ],
    "fork": false
  },
  {
    "repo": "Studysprint",
    "id": 1391678137,
    "original": "A dummy ecommerce store",
    "homepage": "https://studysprintecom.vercel.app",
    "description": "React e-commerce demo with a custom stationery kit builder, wishlist, shopping cart and simulated checkout. No real orders or payments.",
    "website": "https://studysprintecom.vercel.app",
    "topics": [
      "ecommerce",
      "shopping-cart",
      "wishlist",
      "storefront",
      "react",
      "typescript",
      "vite",
      "tailwindcss",
      "expressjs"
    ],
    "fork": false
  },
  {
    "repo": "qprompter-page",
    "id": 1283989054,
    "original": "Qprompter is a extension that lets you build an ordered prompt queue and fire it automatically into any AI chat — with smart delays, image mode, template libraries, and three-layer background execution.",
    "homepage": "https://qprompter-page.vercel.app",
    "description": "Try QPrompter sample queues for video scripts, study sessions and SQL practice. Customize templates, download prompt files and install the Chrome extension.",
    "website": "https://qprompter-page.vercel.app",
    "topics": [
      "qprompter",
      "chrome-extension",
      "prompt-templates",
      "prompt-engineering",
      "chatgpt",
      "landing-page",
      "javascript"
    ],
    "fork": false
  },
  {
    "repo": "qprompter-site",
    "id": 1480254608,
    "original": "Promotional website for QPrompter, the MIT-licensed Chrome extension for queued AI chat workflows.",
    "homepage": null,
    "description": "Try a simulated AI prompt queue in the browser. Explore QPrompter workflows for code review, project briefs and content planning without installing anything.",
    "website": "https://theponytailguy.github.io/qprompter-site/",
    "topics": [
      "qprompter",
      "interactive-demo",
      "prompt-engineering",
      "chrome-extension",
      "browser-extension",
      "javascript",
      "github-pages"
    ],
    "fork": false
  },
  {
    "repo": "sachinsplanet",
    "id": 1465189454,
    "original": "Building practical AI workflow tools, interactive learning apps, and web experiments.",
    "homepage": null,
    "description": "Sachin Gupta’s project directory. Try AI coding tools, a Chrome prompt queue, a SQL playground, an Android study timer and interactive web demos.",
    "website": null,
    "topics": [
      "portfolio",
      "developer-portfolio",
      "data-science",
      "developer-tools",
      "chrome-extension",
      "interactive-learning"
    ],
    "fork": false
  },
  {
    "repo": "build-your-own-x",
    "id": 1284229738,
    "original": "Master programming by recreating your favorite technologies from scratch.",
    "homepage": "https://codecrafters.io",
    "description": "Personal fork of CodeCrafters’ Build Your Own X. Explore programming tutorials for building databases, interpreters and other tools from scratch.",
    "website": "https://codecrafters.io",
    "topics": [
      "programming",
      "tutorials",
      "build-your-own-x",
      "computer-science",
      "learning-resources"
    ],
    "fork": true
  },
  {
    "repo": "register",
    "id": 1433474015,
    "original": "Grab your own sweet-looking '.is-a.dev' subdomain.",
    "homepage": "https://is-a.dev",
    "description": "Personal fork of is-a-dev/register for .is-a.dev subdomain registration. See the upstream project for current rules and submissions.",
    "website": "https://is-a.dev",
    "topics": [
      "is-a-dev",
      "dns",
      "subdomain",
      "domain-registration"
    ],
    "fork": true
  }
]
''')


def gh(*args):
    env = dict(os.environ, GH_HOST='github.com', GH_PROMPT_DISABLED='1')
    result = subprocess.run(
        ['gh', *args], capture_output=True, encoding='utf-8', env=env,
        timeout=60, check=False,
    )
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or 'GitHub CLI returned an error')
    return result.stdout.strip()


def details(item):
    full = OWNER + '/' + item['repo']
    current = json.loads(gh('api', '--hostname', 'github.com', 'repos/' + full))
    if (current.get('id') != item['id'] or current.get('full_name') != full
            or current.get('visibility') != 'public' or current.get('archived')
            or current.get('fork') != item['fork']
            or not current.get('permissions', {}).get('admin')):
        raise ValueError('Repository identity, visibility or admin access changed. Skipped.')
    return current


def diff(item, current):
    changes = []
    desc = current.get('description') or ''
    if desc not in (item['original'] or '', item['description']):
        raise ValueError('Description has changed since review. Skipped.')
    if desc != item['description']:
        changes.extend(['--description', item['description']])
    if item['website']:
        site = (current.get('homepage') or '').rstrip('/')
        if site not in ((item['homepage'] or '').rstrip('/'), item['website'].rstrip('/')):
            raise ValueError('Website has changed since review. Skipped.')
        if site != item['website'].rstrip('/'):
            changes.extend(['--homepage', item['website']])
    before = set(current['topics'])
    missing = sorted(set(item['topics']) - before)
    if len(before) + len(missing) > 20:
        raise ValueError('Adding topics would exceed GitHub’s limit. Skipped.')
    for topic in missing:
        changes.extend(['--add-topic', topic])
    return changes


def update(item):
    full = OWNER + '/' + item['repo']
    current = details(item)
    changes = diff(item, current)
    if not changes:
        print('Already up to date', full)
        return
    gh('repo', 'edit', full, *changes)
    updated = details(item)
    if diff(item, updated) or not set(current['topics']).issubset(updated['topics']):
        raise ValueError('Incomplete verification. Check the current About panel.')
    print('Verified', 'https://github.com/' + full)


def main():
    cli = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument('--apply', action='store_true', help='Apply changes with GitHub CLI')
    cli.add_argument('--include-forks', action='store_true', help='Include the two public forks')
    cli.add_argument('--only', action='append', choices=[x['repo'] for x in PLAN])
    args = cli.parse_args()
    selected = [i for i in PLAN if not args.only or i['repo'] in args.only]
    if args.only and not args.include_forks and any(i['fork'] for i in selected):
        cli.error('Use --include-forks for the selected fork.')
    selected = [i for i in selected if args.include_forks or not i['fork']]
    if not args.apply:
        print('Preview only. No changes have been made.')
        for i in selected:
            print('\nhttps://github.com/' + OWNER + '/' + i['repo'])
            print(i['description'])
            if i['website']:
                print(i['website'])
            print(' '.join(i['topics']))
        print('\nRun again with --apply to update the selected repositories.')
        return 0
    if not shutil.which('gh'):
        cli.error('Install GitHub CLI from https://cli.github.com/ and run gh auth login.')
    login = gh('api', '--hostname', 'github.com', 'user', '--jq', '.login')
    if login.lower() != OWNER.lower():
        cli.error('Sign into GitHub CLI as ' + OWNER + ' first.')
    failures = 0
    for i in selected:
        try:
            update(i)
        except (KeyError, ValueError, RuntimeError, subprocess.TimeoutExpired) as exc:
            failures += 1
            print(i['repo'], str(exc), file=sys.stderr)
    return 1 if failures else 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as exc:
        sys.exit(str(exc))
