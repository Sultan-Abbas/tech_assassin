# TechAssassin: full project context

Content channel about agentic AI, run by Sultan. This file records everything decided up to 29 December 2026. Read it before starting any task.

## 1. Rules to always follow

- The name is one word: **TechAssassin**. Never "Tech Assassin" or "The Tech Assassin".
- Keep videos as short as possible.
- Use simple words and short sentences. No hype.
- Keep designs minimal.
- **No music unless Sultan asks for it.** Use his voice, other vocals, and natural sound effects by default, and do not suggest adding a music track. Video 2 is an exception: he chose a track himself, kept very quiet under his voice.
- Sultan gives rough ideas, often by voice. Improve them, keep his meaning, and say what changed and why.
- When he edits a design himself, keep his edits.
- Check facts before they go into a script. Correct technical mistakes, because developers will be watching.
- Never publish his phone number or email. Do not link his CV publicly, because it shows both.

## 2. Who Sultan is

- Muhammad Sultan Abbas, Islamabad, Pakistan. AI & software engineer and 3D generalist artist.
- Studying Bachelor of Software Engineering at COMSATS University, Wah Campus (expected September 2028). ACM Society member.
- 3+ years of hands-on experience, according to his CV.
- IBM RAG and Agentic AI Professional Certificate (Coursera, August 2026).
- Has studied machine learning, deep learning and the transformer encoder, and is still learning.
- Wants to keep improving as a 3D artist too.
- Speaks English and Urdu.
- GitHub: https://github.com/Sultan-Abbas
- 3D portfolio: https://www.instagram.com/sultan.3dart/

**Skills:** LangChain, LangGraph, RAG and agentic RAG, MCP, vector databases, LLM evaluation, Python, FastAPI, Docker, Airflow, TensorFlow/Keras, SQL, MongoDB, React, TypeScript, React Native, Flutter, Azure, Blender, DaVinci Resolve.

**Work**

- Full stack mobile app developer, Majlis Al Ruwad (MajlisLink), since September 2026. B2B service marketplace in the UAE: Flutter, Node.js, Stripe Connect, AWS.
- Full stack AI engineer, Rapidly.ai, since August 2026. AI agent marketplace with 31 agents: Next.js, FastAPI, LangGraph, Three.js. Site: https://www.rapidly-ai.com
- Freelance 3D generalist on Fiverr since January 2021.

**Projects that could become videos**

- Taskit: study planner with an AI assistant (section 4)
- Bookora: AI chatbot that answers questions from books, using RAG
- Research agent that scores its own output with an LLM (good for the evals video)
- Email automation agents
- Heart disease detection, weather prediction pipeline, customer churn, salary estimation, SMS spam detection

## 3. What the channel is for

- Show how a student learns AI, and what other people can learn from it.
- Find real-life problems and use cases, build AI agents or apps that solve them, and make content about the process.
- Also cover AI agents in general and tech updates.

**Rotate three types of video**

1. **Build:** solve a real problem with an agent
2. **Learn:** one idea, simply explained
3. **Update:** one piece of tech news and why it matters

His 3D work can tie the videos together, with the robot ninja as the host. Idea for Video 1: animate the robot in Blender as just a brain first, then it gets hands, then the katana.

**Platform:** Instagram is assumed. He said "install logo", which was taken to mean Instagram, and he did not correct it. He also asked for a "shorts bio", so YouTube Shorts is possible.

## 4. Taskit, the main example app

- Spelling: the CV says **Taskit**; he has also written "Tasket". Video 2 uses Taskit on screen, the same as the app itself.
- Offline-first study planner for Android and web, built in a team of two (December 2026).
- Stack: Flutter, Dart, Provider, GoRouter, Hive, Supabase, FastAPI, LangGraph, MCP, Groq, Vercel.
- The AI assistant turns a goal into a day-by-day plan.
- It saves the plan **only after the user agrees**. It can add data, but never edit or delete it. Never say it adds plans automatically.
- Other features: subtasks, reminders, calendar, progress charts, guest access. 56 app tests and 39 server tests.
- He plans to connect Taskit's MCP tool to Claude. Not done yet.

## 5. How to explain AI agents

**Sultan's own idea:** we use LLMs for daily tasks. An LLM is trained on internet data and doesn't know our current situation. So we use it as the brain, give it tools as hands, and give it context through web search and prompts. Evals tell us how well it works. Then comes memory. His example is an agent that reads the trends and updates you every day.

**Use these comparisons**

- LLM = brain
- Tools = hands
- Goal and instructions = context
- Evals = testing it again and again, and scoring the results

**Corrections already made**

- MCP is the standard that connects tools. It is not the tools or the hands themselves.
- Evals measure how well an agent works. They do not prove it is always right.
- Memory gets its own video. It should cover the different types of agent memory.

**The sewing machine story (his idea)**

People thought sewing machines would end tailoring. They gave tailors a faster tool instead. AI agents are the same.

- Checked fact: a Paris workshop had 80 sewing machines making army clothing by 1830. A mob of tailors destroyed them in 1831 because they feared for their livelihood.
- Source: Science Museum Group, https://collection.sciencemuseumgroup.org.uk/objects/co44718
- The inventor was Barthélemy Thimonnier.

**Lines to use on screen** (original, no credit needed)

- "A brain without hands can only talk."
- "Don't fight the machine. Learn to drive it."

## 6. Scripts

### Video 1, current version: Intro (106 words, about 42 seconds)

The script is in `content-creation/scripts/video-1-intro-to-ai-agents.txt`. Edit it there, not here.

- Message: the sewing machine became a key part of a tailor's work, and AI can help us work faster and deliver sooner in the same way.
- The example is Claude. Taskit is saved for the second video.
- The brain, hands and context comparison was taken out of Video 1. Use it in a later video about what an AI agent is.

### Video 2, final: An AI agent makes my plan (169 words, 69 seconds)

Finished on 29 December 2026 (draft 13). The script, as recorded, is in `content-creation/scripts/video-2-ai-agent-builds-my-plan.txt`.

- Urdu and English mixed. Sultan's voice only, with a 3D toy-brick style student as the character. He is not on camera.
- Example: "Teach me agentic memory and make a 20-day plan".
- Message: a chatbot's plan gets forgotten in the chat. An agent asks first, then adds it to your tasks and reminds you.
- Focus on what the agent does, not on the whole app.
- Look: Taskit's colours and the Gabarito font. The agent robot plays the AI. The sword mascot appears only as the logo at the end.
- The app's link goes in the pinned comment.
- Keep important text out of the bottom fifth of the screen, because Instagram covers it.

### Earlier, longer version: What is an AI agent? (about 75 seconds)

Sultan liked this one but wanted it shorter. Reuse it for a longer video.

**Hook:** In 1831, a mob of tailors in Paris smashed 80 sewing machines. They thought the machine would end their jobs. But we still have tailors. They just got a faster tool. Today, people say the same thing about AI agents.

**Problem:** So what is an AI agent? Start with an LLM, like the one behind ChatGPT. It learned from a huge amount of data, but that training stopped at some point. On its own, it doesn't know today's news, and it doesn't know you.

**Brain, hands, context:** So we use the LLM as the brain. Say you want the latest trends every morning. A brain alone can't do that. It needs hands. Those are tools, like web search. MCP is a standard way to plug them in. Then give it context: your goal and your instructions.

**Evals:** Brain, hands, context. Now you have an agent. But can you trust it? That's what evals are for: you test it again and again, and score the results.

**Close:** The sewing machine didn't replace the tailor's skill. An agent won't replace yours. Learn to use the machine. Next video: how AI agents remember. Follow TechAssassin.

### Next videos

1. How I built Taskit's AI agent
2. What is MCP? Explained with Taskit
3. How AI agents remember (types of memory)
4. How to test an agent with evals
5. A follower's problem, solved with an agent

## 7. Bio options (none chosen yet)

All are under Instagram's 150-character limit.

**1. Builder (recommended)**

I build AI agents, apps & 3D ⚔️
IBM-certified in RAG & Agentic AI
Sharing what works and what breaks

If the goal is clients, change the last line to: DM me to build yours

**2. Assassin style**

Silent code. Sharp agents. 🥷
AI engineer | LangGraph • RAG • Flutter
Real builds, no hype

**3. AI and 3D**

AI engineer by day, 3D artist by night 🤖
Building AI agents and showing how
3D work: @sultan.3dart

**4. Very short**

I build AI agents that do the work ⚔️

**Earlier general options, written before the CV**

- Cutting through tech noise ⚔️ / AI, tools & tips, straight to the point / Follow to stay sharp
- Silent. Sharp. Always updated. 🥷 / Taking out bad tech, one post at a time / AI • Gadgets • Apps
- Tech and AI made simple 🤖 / Quick tips you can use today / New here? Start with the pinned post 👇
- Your tech problems, eliminated. ⚔️🤖

**Name field:** TechAssassin | AI Engineer
**Link:** GitHub, or rapidly-ai.com if he is allowed to promote it. Not the CV.

## 8. Logo and brand

**Final logo:** a soft 3D white robot ninja head with a black visor and angry eyes. One big katana runs behind it, handle at top right, blade tip at bottom left.

**What Sultan asked for, in order**

1. A minimal logo with a dagger or sword. Reference: a soft white shape on a black app icon, from Pinterest ("Offtop - Jun Hong", Behance). Inspiration only, never copy it.
2. First ideas: soft dagger, T dagger, hidden blade A, power dagger. He liked the soft dagger but wanted a katana.
3. Then a katana inside a mountain, then AI or a robot instead of the mountain.
4. The robot ninja became design 1. He asked for a soft 3D body and a katana tip coming out at the bottom left.
5. He sent a photo of a real katana. The blade became long, slim and evenly wide, with one smooth curve, a small guard and a long handle with a row of five diamonds.
6. Then a vector version, an inverted version, a black background and an Instagram version.

**Colors and type**

- Black #111214, off-white #F4F4F6, light grey background #E4E4E8
- Font: Outfit SemiBold (600)
- White robot on dark backgrounds, black robot on light backgrounds
- **Red is only for danger in videos** (for example a smash, or people fearing AI). Everything else stays black and white, apart from the caption highlight.
- Captions highlight each word as it is spoken: black text on a yellow box (#FFD22E). Danger words get a red box with white text.
- The logo never has red. Keep its normal eyes.
- For AI agents in videos, use the agent robot with a body and hands, not the sword mascot. Its eyes are red only when AI is shown as a danger, and normal when AI is helping.
- The sword mascot is only for the TechAssassin logo.

**Not used:** the ChatGPT logo, because the account could look like it is run by OpenAI.

### Files

| File | Use |
| --- | --- |
| techassassin-profile-picture.png | Instagram, 1080 x 1080, fitted for the round crop |
| techassassin-black-background.png | White robot on black, 2048 x 2048 |
| robot-ninja-soft.png | White robot, transparent, 1024 x 1024 |
| robot-ninja-soft-black.png | Black robot, transparent, 1024 x 1024 |
| techassassin-logo.svg | Icon with the name beside it, for light backgrounds |
| techassassin-icon.svg | App-style icon on a black rounded square |
| techassassin-mark.svg | Shaded mark, transparent, for dark backgrounds |
| techassassin-mark-black.svg | Solid black, for print |
| techassassin-mark-white.svg | Solid white, for print on dark colors |

When uploading to Instagram, don't zoom in on the crop screen, or the sword may be cut off.

### Where everything is

- Repo: `content-creation/scripts` for scripts (.txt files), `content-creation/assets` for images and other assets
- Drive, TechAssassin folder: https://drive.google.com/drive/folders/1DcoMFLF6hF21OMM-S8AQ7oLwgVKJkJzt
- Drive, assets: https://drive.google.com/drive/folders/1tmU1W-wP69t9vhnXohj9OffZx0xiQmAK
- Drive, scripts: https://drive.google.com/drive/folders/1-dl5K_TVaO8JrdOK1mZTR2KmQ9RVx2LH
- Video 1 script (Google Doc): https://docs.google.com/document/d/1gpRC2LM_vLKiFQy8XQqeZz4hIsFWsRvzX8LoArw34Mc/edit
- Logo canvas with every design idea: https://claude.ai/artifact/TGeEcwHCSuBsyNYyMU1wsN

These links are private to Sultan's accounts. A Claude Code session needs the files in the repo, or Google Drive connected, to use them.

## 9. Working with Claude Code

- Plan: use Claude Code in the cloud to build Taskit and the agents. Use Claude chat for scripts and design.
- Keep this file in the top folder of the repo. Update it when a decision changes.
- Good first task: connect Taskit's MCP tool.
- Never commit API keys, passwords or .env files.

## 10. Still to decide

- On camera for later videos? Videos 1 and 2 use voiceover with animation.
- Main goal: growing an audience or getting clients?
- Which bio?
- Which platforms besides Instagram? Are banners needed?
- Is Taskit's code already on GitHub?

## 11. Next steps

1. Answer the open questions above.
2. Record Taskit making a real plan.
3. Write the agent memory script.
4. Connect Taskit's MCP tool.
