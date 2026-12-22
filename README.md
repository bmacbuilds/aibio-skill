# AI Bio

A free skill provided by AI Bio that acts as your personal Brand Manager. The skill looks for creative ways to answer the questions that your future customers ask, creates knowledge base pages and distributes your brand across the Internet for human and AI agent visibility, with the goal of getting more recommendations and leads from ChatGPT.

AI Bio, by Ownbox: https://aibio.site

## What it does

Type `/aibio`, or ask for your AI Bio in any app, and the first reply is a suggested bio, written from what your AI already knows about your work: this conversation, your memories and the past chats it may use. No interview and no questionnaire.

One command does the rest. Type the word after `/aibio`, or say it in your own words. In Claude Code the command’s full name is `/aibio:aibio` (Claude Code puts the plugin’s name first; start typing `/aibio` and pick it), so there it is `/aibio:aibio check`, and so on.

| Type | What it does |
|---|---|
| `/aibio` | Writes your bio. Anything after it is the change you want: `/aibio feature my podcast`. |
| `/aibio pages` | Suggests and writes the pages that answer the questions your customers ask. |
| `/aibio spread` | Drafts the profiles and posts that carry your AI Bio to where your customers and AI apps look. You post them yourself. |
| `/aibio check` | Says what this AI knows about you, compares it with your AI Bio, and offers the fix. |
| `/aibio testimonials` | Drafts the email that asks a past client for a quote, then adds the quotes you confirm. |
| `/aibio faq` | Turns the questions in your customers’ emails into your FAQ. |
| `/aibio send` | Gets your update to AI Bio, where you review it and publish it yourself. |

It works for a person or a company.

## Add it

**Claude (web, desktop and phone):** in Customize, Plugins, choose Add marketplace and enter `bmacbuilds/aibio-skill`, turn on Sync automatically, then add **AI Bio**. Or download [ai-bio.zip](https://github.com/bmacbuilds/aibio-skill/releases/latest/download/ai-bio.zip) and upload it in Customize, Skills.

**Claude Code:**

```
/plugin marketplace add bmacbuilds/aibio-skill
/plugin install aibio@aibio-skill
```

Then type `/aibio:aibio`.

**ChatGPT, Gemini, Perplexity and other AI apps:** for one chat, open [AI-Bio-instructions.md](AI-Bio-instructions.md), paste it into the chat (or attach it) and say “Use this to write my AI Bio now.” To keep it, set it up once:

- **ChatGPT, as a GPT:** in GPTs, Create, Configure. Name it AI Bio, paste [AI-Bio-app-instructions.md](AI-Bio-app-instructions.md) into Instructions, upload [AI-Bio-instructions.md](AI-Bio-instructions.md) under Knowledge, turn on Web search, and add the starters “/aibio”, “/aibio check”, “/aibio pages” and “/aibio spread”.
- **Gemini, as a Gem:** in Gems, New Gem. Name it AI Bio, paste [AI-Bio-app-instructions.md](AI-Bio-app-instructions.md) into Instructions and add [AI-Bio-instructions.md](AI-Bio-instructions.md) under Knowledge.
- **Perplexity, as a Space:** create a Space named AI Bio, paste [AI-Bio-app-instructions.md](AI-Bio-app-instructions.md) into its instructions and add [AI-Bio-instructions.md](AI-Bio-instructions.md) to its files.
- **Where your AI app takes skills** (ChatGPT’s business plans, Perplexity Computer, Gemini as it rolls out), upload [ai-bio.zip](https://github.com/bmacbuilds/aibio-skill/releases/latest/download/ai-bio.zip).

Then type `/aibio`, or say “Write my AI Bio”.

## How your updates reach AI Bio

Ask in your own words (“Add my new podcast to my AI Bio and feature it”) and say yes to the change:

- **Paste it in:** your AI reads your live page at aibio.site, makes the change, keeps everything else and gives you the whole page in one block. Copy it, open [aibio.site/account](https://aibio.site/account), choose **Import update** and paste it.
- **With a paid AI Bio or an Ownbox**, it proposes each page for your approval in AI Bio.

Either way, AI Bio shows you what changes, and you publish it.

It never publishes anything itself, and it keeps private things private: no health, family, finances, private conversations, unannounced work or confidential clients.

No account is needed to use the skill. Claim your AI Bio free at https://aibio.site.
