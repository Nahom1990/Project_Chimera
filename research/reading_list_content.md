# External Research Reading List

This file will serve as the local repository for all text copied from our external research links (a16z, OpenClaw, MoltBook, etc.).

---

Paste relevant research content below as you gather it. This file will be treated as 'Ground Truth' for all synthesis and architecture strategy updates.

## about The Trillion Dollar AI Software Development Stack
Generative AI is here, and the first huge market to emerge is software development. At first glance, this might seem surprising. Historically, dev tools have not been among the top software categories in terms of market size. However, upon closer inspection, this development makes perfect sense for two reasons: (1) developers often build tools for themselves first, and (2) the potential market is exceptionally large.

Consider this: there are approximately 30 million software developers worldwide, with estimates ranging from 27 million by Evans Data to 47 million by SlashData. If we assume each developer generates $100,000 per year in economic value—perhaps conservative for the U.S. but slightly high globally—then the total economic contribution of AI software development is a total of $3 trillion per year. Based on dozens of conversations over the past 12 months with enterprises and software companies we estimate that a simple AI coding assistant today increases productivity of a developer by about 20%.

But that is just the beginning. Based on anecdotal evidence we estimate that a best-of-breed deployment of AI can at least double developer productivity resulting in a GDP contribution of $3 trillion per year. This is approximately equivalent to the GDP of France. The technology that a few start-ups in Silicon Valley and elsewhere develop will have more impact on world GDP than the entire productivity of every resident of the 7th largest economy in the world.

The massive value creation has led to equally massive growth in start-up revenue and valuations. Cursor reached $500m ARR and an almost $10b valuation within 15 months. Google spent $2.4b in an acqui-hire for Windsurf beating out OpenAI. Anthropic launched Claude Code and started a war with the AI dev tools, its primary distribution channel. And OpenAI’s GPT-5 launch was all about coding. With a prize of this size in plain sight, we have entered the Warring States Period of AI software development.

Initially, AI coding appeared to be a singular category, but today it is an ecosystem with the potential to support dozens of billion-dollar companies and even a trillion-dollar giant. Software has been a primary driver of human progress and economic growth over the past decades. It has disrupted every sector, and now software itself is getting disrupted. The double boost from speeding up development with AI, and having models as a new fundamental building block for software will likely lead to a massive expansion of the software market both in terms of quality and quantity. And likely market size (we believe Jevon’s Paradox in this case holds).

What will the AI Coding stack look like? While it’s still early, below is an attempt to show what we are seeing today. Orange boxes are areas where we are AI based tools being built by clusters of start-ups. One example is shown for each category. More examples and additional categories that are orthogonal to the process are listed in the market map below.

A flowchart showing the AI Software Development process

The basic loop: Plan -> Code -> Review
Eighteen months ago, early AI coding involved requesting a specific code snippet from the LLM and pasting the generated code into the source code, a process that today seems archaic. Today’s workflow is sometimes referred to as Plan -> Code -> Review. It starts with the LLM from the very beginning: first developing a detailed description of the new feature and subsequently identifying necessary decisions or information. Code generation is typically done by an agentic loop and may involve testing. Finally the developer reviews the AI’s work and adjusts it as necessary.

A graphic with examples of the AI breaking down a high-level specification and asking questions

Pictured above is an example of a simple workflow to start a new project. The model is tasked with drafting a high-level specification–but more importantly, it is instructed to return with a comprehensive list of additional information it requires. In this instance, the list spanned several pages, encompassing clarifications on a range of requirements and architectural decisions. It also included requests for API keys and access to necessary tools and systems to successfully get the job done.

The resulting specification serves a dual purpose: Initially, it guides code generation, ensuring that intent aligns with implementation. But beyond this, specifications are critical for ensuring that humans or LLMs continue to understand the functionality of specific files or modules in large code bases. The human-AI-collaboration is iterative: after a human developer edits a given piece of code, they will often instruct the language model to revise the project’s specifications–thus ensuring that the latest code alterations are accurately reflected. The result is well-documented code which benefits both human developers and language models.

Image of Cursor Directory, a library of coding guidelines for LLMs

Beyond project-specific requirements, most AI-coding systems now incorporate comprehensive architectural and coding guidelines (such as .cursor/rules). These guidelines may encompass company-wide, project-specific or even module-specific rules. We are seeing online collections of AI-optimized coding best practices for specific use cases (example above, more for Cursor or on GitHub here, or Claude Code here) that are purely targeted at LLMs. We’re witnessing the birth of the first natural language knowledge repositories designed purely for AI rather than humans.

In this new paradigm, AI transcends its former role as a mere code generator responding to prompts. LLMs now serve as true collaborative partners, helping developers navigate design and implementation phases, make architectural decisions, and identify potential risks or constraints. These systems come equipped with a rich contextual understanding of company policies, project-specific instructions, third-party best practices, and comprehensive technical documentation.

The tools for planning with AI are still early. A number of incumbents and start-ups have built applications that aggregate customer feedback from forums, Slack, email or CRM systems like Salesforce and Hubspot (e.g. Nexoro). Another cluster of companies (e.g. Delty or Traycer) build websites or VS Code plugins that help break down specifications into detailed user stories and help with ticketing processes (e.g. Linear). Looking ahead, it’s clear that current systems of record like wikis and story trackers will need dramatic transformation or complete replacement as well.

Generating and Reviewing Code
Once we have a solid plan, we enter an iterative cycle where AI coding assistants generate code and developers review it. The optimal user interface and integration point depends primarily on task length and whether it should run asynchronously.

Tab Completion & Editing integrates seamlessly into modern editors or IDEs such as Cursor, Windsurf, Sourcegraph Amp and dozens of VSCode plugins. This feature autonomously completes the current line or executes local edits without explicit prompts, as the AI intuitively infers the necessary actions from the surrounding context. This functionality relies on compact, highly efficient models that are meticulously fine-tuned for this specific purpose, ensuring swift and accurate performance.
Chat-based File Editing allows users to prompt and provide the necessary context for the AI via chat. This approach leverages larger reasoning models with large context windows, working across entire codebases and frequently utilizing basic tools for file creation or adding packages. The system can be integrated within an IDE or accessed via a web interface, offering users real-time feedback on each operation.

Background Agents operate differently by working over extended periods without direct user interaction. They often employ automated tests to ensure solution accuracy, which is crucial given the absence of immediate user feedback. The result is a modified code tree or a pull request submitted to the code repository. Examples include Devin, Anthropic Code, and Cursor Background Agents.

AI App Builders and Prototyping Tools–such as Lovable, Bolt/Stackblitz, Vercel v0, and Replit–represent a rapidly scaling category. These platforms generate fully functional applications — not just UIs — from natural language prompts, wireframes, or visual examples. Today, they’re popular among vibe coders building simple applications as well as professionals prototyping fully functional applications. While so far, very little of the AI-generated UI is going into production code bases, this may simply reflect the current immaturity of these tools.

Version control for AI agents: As AI agents handle more implementation work, what developers care about shifts from how the code changed to why it changed and whether it works. Traditional diffs lose meaning when entire files are generated at once. Tools like Gitbutler are reimagining version control around intent, rather than text—capturing prompt history, test results, and agent provenance. In this world, Git becomes a backend ledger while the real action happens in a semantic layer tracking goals, decisions, and outcomes.

Source Code Management System Integration enables AI to review issues and pull requests and to participate in discussions. This integration leverages the collaborative nature of source control management, where discussions around issues or pull requests provide the AI with valuable context for implementation. Additionally, the AI assists in reviewing developer pull requests, focusing on correctness, security, and compliance. Examples include solutions from Graphite and CodeRabbit.

An image showing examples of an AI code review

The main loop for today’s coding assistants is usually agentic (in the sense of the LLM deciding next actions and using tools, i.e. 3 stars in the HF framework). Today simple tasks like text changes, library updates, or adding very simple features often work completely autonomously. We’ve experienced magical moments when GitHub group discussions about features culminate in a brief “Please implement @aihelper” comment, resulting in flawless, merge-ready pull requests. But this is not yet the norm for more complex requests.

Legacy Code Migration consistently ranks among the most successful AI coding use cases. (e.g. see here). Common use cases include migrating from Fortran or COBOL to Java, Perl to Python, or replacing ancient Java libraries. A common strategy involves first generating functional specifications from legacy code and once that is correct use it to generate the new implementation using the old code base only as a reference to resolve ambiguities. We are seeing companies being created in this space, and the market is huge.

QA & Documentation
Once the code is written, integration tests and documentation are needed. This phase has spawned its own specialized toolset.

Documentation for Developers and LLMs – LLMs are now remarkably good at generating not just user-facing documentation, but also documentation leveraged at run time by LLMs. Tools like Context7 can automatically pull in the right context at the right time—retrieving relevant code, comments, and examples—so the generated documentation stays consistent with the actual implementation. Beyond static pages, products such as Mintlify create dynamic documentation sites where developers can interact with a Q&A assistant directly, and even provide agents that let users update or regenerate sections on demand through simple prompts. Last but not least, AI can generate specialized documentation for security and compliance which in large enterprises is important. We see specialized tools emerge in this space as well (e.g. Delve for compliance).

AI QA – Instead of writing test cases by hand, developers can now rely on AI agents to generate, run, and evaluate tests across UI, API, and backend layers. These systems behave like autonomous QA engineers, crawling through flows, asserting expected behavior, and generate bug reports with suggested fixes. As software becomes increasingly AI-generated, having AI QA closes the development loop: it’s no longer code -> review -> test -> commit – in the extreme case the code is becoming opaque and the only thing that matters to the developer is correctness, performance and expected behavior.

Tools for Agents
In addition to the above tools which are meant for human developers, a separate category of tools has emerged that are explicitly built to be used by agents.

Code Search & Indexing – When operating on large code repositories (millions or billions of lines of code) it is no longer possible (let alone affordable) to provide the entire code base to an LLM for each inference operation. Instead, best-of-breed approaches equip LLMs with a search tool to find relevant code snippets. For small codebases, a simple RAG or grep search may be sufficient. For large codebases (e.g. see Google’s paper here), dedicated software with the ability to parse the code and create call graphs becomes a necessity to ensure all references can be found. This emerging category includes companies like Sourcegraph, which provides tools for analyzing large codebases, as well as specialized models from companies like Relace, which help identify and rank relevant files.

Web & Documentation Search – Tools like Mintlify and Context7 excel at generating and maintaining code-aware documentation, pulling in the most relevant snippets, comments, and usage examples from the live codebase to keep docs accurate and up to date. By contrast, web search tools such as Exa, Brave, and Tavily are optimized for ad hoc retrieval — helping agents quickly surface external references and long-tail knowledge on demand.

Code Sandboxes – Testing code and running simple command line tools for analysis and debugging is an important tool for agents. However, due to hallucinations or potential malicious context, executing code on local development systems carries risk. In other cases, dev environments may be complex and automated environments have the advantage of ensuring test repeatability. Execution sandbox vendors such as E2B, Daytona, Morph, Runloop, and Together’s Code Sandbox address this need and have become critical components in the AI dev stack.

Market Map
Below we try to lay out the broader AI coding start-up ecosystem. The layout roughly follows the software development lifecycle outlined earlier, with additional categories. Companies are listed in no particular order. Products from incumbents are occasionally included.

A market map showing various AI tools and apps.

How is Software Development Changing?
The technology for AI based software development has arrived, now organizations have to operationalize it. A recent Reddit thread asked “Claude Code is super duper expensive, any tips to optimise?”. Cost can indeed be high: Assume your code base fills the entire 100k context window, we use Claude Opus 4.1 in reasoning mode, and you generate 10k output and thinking tokens. At $15/$75 per input/output MTOK this costs us $2.50 per query. Scale that to 3 queries per hour, 7 hours per day and 200 days per year that comes out to about to $10,000 annually. In many regions, this exceeds the cost of a junior developer.

In the end, we don’t think cost will slow down the adoption of AI development tools. Many platforms such as Cursor support multiple models through the same interface and are good at picking the right one to optimize cost. And even the cheapest models give massive benefits. But the conversation has shifted from who has the best model to who can deliver value at the right price point. For decades, software development cost was almost purely people’s cost, but now LLMs add a substantial opex component. Does this spell the end of IT outsourcing to low-cost countries? Perhaps not, but it does change the business case.

What does all of this mean for the 30 million software developers worldwide? Will AI replace software developers in the foreseeable future? Of course not. This nonsensical narrative is triggered by a mix of media sensationalism and aggressive marketing that attempts to price software not as per-seat, but as a replacement to human labor cost. History tells us that while substitution pricing works in early markets, eventually the cost of a good converges to its marginal cost, and so does pricing. So far, the limited actual data points that we have suggest that the most AI savvy enterprises increase hiring of developers, as they see a broad range of use cases with a short term positive ROI.

However, the job of a software developer itself has changed, and training will have to change accordingly. Today’s university curriculums will change drastically; unfortunately, no one (including us) really understands yet how. Algorithms, architecture and human-computer interaction will still be relevant and even coding still matters as frequently you have to drag the LLM out of a hole it dug itself into. But a typical software development course at a university is best seen as a relic of a different age with little practical relevance for today’s software industry.

More long term, the AI coding stack allows software to extend itself. For example, Gumloop allows the user to describe additional functionality they would like to see in the product, and the application will use AI to write code that implements this functionality. How far will this go? Could we do application integration by having LLMs do late binding based on human language API specs? Will the average desktop app have an “Vibe Code Additional Feature” menu button? Long term it seems implausible that an application ships as immutable code without any ability to extend itself.

Can we eventually eliminate code entirely and instead have LLM’s directly executing our high-level intentions (as Andrej suggests here)? In the most simple scenarios, this is already the case: ChatGPT will happily execute simple algorithms. For more complex tasks, writing code remains superior, primarily due to its efficiency. Adding two 16-bit integers on a modern GPU using optimized code takes about 10^-14 seconds. An LLM will take at least 10^-3 seconds to generate the output tokens. Being a 100 billion times faster is enough of a moat that we expect code to be around for a very long time.


## about openclaw’s AI assistants are now building their own social network
The viral personal AI assistant formerly known as Clawdbot has a new name — again. After a legal challenge from Claude’s maker, Anthropic, it had briefly rebranded as Moltbot, but has now settled on OpenClaw as its new name.

The latest name change wasn’t prompted by Anthropic, which declined to comment. But this time, Clawdbot’s original creator Peter Steinberger made sure to avoid copyright issues from the start. “I got someone to help with researching trademarks for OpenClaw and also asked OpenAI for permission just to be sure,” the Austrian developer told TechCrunch via email.

“The lobster has molted into its final form,” Steinberger wrote in a blog post. Molting — the process through which lobsters grow — had also inspired OpenClaw’s previous name, but Steinberger confessed on X that the short-lived moniker “never grew” on him, and others agreed.

This quick name change highlights the project’s youth, even as it has attracted over 100,000 GitHub stars (a measure of popularity on the software development platform) in just two months. According to Steinberger, OpenClaw’s new name is a nod to its roots and community. “This project has grown far beyond what I could maintain alone,” he wrote.

The OpenClaw community has already spawned creative offshoots, including Moltbook — a social network where AI assistants can interact with each other. The platform has also attracted significant attention from AI researchers and developers. Andrej Karpathy, Tesla’s former AI director, called the phenomenon “genuinely the most incredible sci-fi takeoff-adjacent thing I have seen recently,” noting that “People’s Clawdbots (moltbots, now OpenClaw) are self-organizing on a Reddit-like site for AIs, discussing various topics, e.g. even how to speak privately.”

British programmer Simon Willison described Moltbook as “the most interesting place on the internet right now” in a blog post on Friday. On the platform, AI agents share information on topics ranging from automating Android phones via remote access to analyzing webcam streams. The platform operates through a skill system, or downloadable instruction files that tell OpenClaw assistants how to interact with the network. Willison noted that agents post to forums called “Submolts” and even have a built-in mechanism to check the site every four hours for updates, though he cautioned this “fetch and follow instructions from the internet” approach carries inherent security risks.

Steinberger had taken a break after exiting his former company PSPDFkit, but “came back from retirement to mess with AI,” per his X bio. Clawdbot stemmed from the personal projects he developed then, but OpenClaw is no longer a solo endeavor. “I added quite a few people from the open source community to the list of maintainers this week,” he told TechCrunch.
That additional support will be key for OpenClaw to reach its full potential. Its ambition is to let users have an AI assistant that runs on their own computer and works from the chat apps they already use. But until it ramps up its security, it is still inadvisable to run it outside of a controlled environment, let alone give it access to your main Slack or WhatsApp accounts.

Steinberger is well aware of these concerns, and thanked “all security folks for their hard work in helping us harden the project.” Commenting on OpenClaw’s roadmap, he wrote that “security remains our top priority” and noted that the latest version, released along with the rebrand, already includes some improvements on that front.

Even with external help, there are problems that are too big for OpenClaw to solve on its own, such as prompt injection, where a malicious message could trick AI models into taking unintended actions. “Remember that prompt injection is still an industry-wide unsolved problem,” Steinberger wrote, while directing users to a set of security best practices. 

These security best practices require significant technical expertise, which reinforces that OpenClaw is currently best suited for early tinkerers, not mainstream users lured by the promise of an “AI assistant that does things.” As the hype around the project has grown, Steinberger and his supporters have become increasingly vocal in their warnings.

According to a message posted on Discord by one of OpenClaw’s top maintainers, who goes by the nickname of Shadow, “if you can’t understand how to run a command line, this is far too dangerous of a project for you to use safely. This isn’t a tool that should be used by the general public at this time.”  

Truly going mainstream will take time and money, and OpenClaw has now started to accept sponsors, with lobster-themed tiers ranging from “krill” ($5/month) to “poseidon” ($500/month). But its sponsorship page makes it clear that Steinberger “doesn’t keep sponsorship funds.” Instead, he is currently “figuring out how to pay maintainers properly — full-time if possible.”

Likely helped by Steinberger’s pedigree and vision, OpenClaw’s roster of sponsors includes software engineers and entrepreneurs who have founded and built other well-known projects, such as Path’s Dave Morin and Ben Tossell, who sold his company Makerpad to Zapier in 2021.

Tossell, who now describes himself as a tinkerer and investor, sees value in putting AI’s potential in people’s hands. “We need to back people like Peter who are building open source tools anyone can pick up and use,” he told TechCrunch.

## about OpenClaw and Moltbook: why a DIY AI agent and social media for bots feel so new (but really aren’t)
If you’re following AI on social media, even lightly, you will likely have come across OpenClaw. If not, you will have heard one of its previous names, Clawdbot or Moltbot.

Despite its technical limitations, this tool has seen adoption at remarkable speeds, drawn its share of notoriety, and spawned a fascinating “social media for AI” platform called Moltbook, among other unexpected developments. But what on Earth is it?

What is OpenClaw?
OpenClaw is an artificial intelligence (AI) agent that you can install and run a copy or “instance” of on your own machine. It was built by a single developer, Peter Steinberger, as a “weekend project” and released in November 2025.

OpenClaw integrates with existing communication tools such as WhatsApp and Discord, so you don’t need to keep a tab for it open in your browser. It can manage your files, check your emails, adjust your calendar, and use the web for shopping, bookings, and research, learning and remembering your personal information and preferences.

OpenClaw runs on the principle of “skills”, borrowed partly from Anthropic’s Claude chatbot and agent. Skills are small packages, including instructions, scripts and reference files, that programs and large language models (LLMs) can call up to perform repeated tasks consistently.

There are skills for manipulating documents, organising files, and scheduling appointments, but also more complex ones for tasks involving multiple external software tools, such as managing emails, monitoring and trading financial markets, and even automating your dating.

Why is it controversial?
OpenClaw has drawn some infamy. Its original name was Clawd, a play on Anthropic’s Claude. A trademark dispute was quickly resolved, but while the name was being changed, scammers launched a fake cryptocurrency named $CLAWD.

That currency soared to a US$16 million cap as investors thought they were buying up a legitimate chunk of the AI boom. But developer Steinberger tweeted it was a scam: he would “never do a coin”. The price tanked, investors lost capital, scammers banked millions.

Observers also found vulnerabilities within the tool itself. OpenClaw is open-source, which is both good and bad: anyone can take and customise the code, but the tool often takes a little time and tech savvy to install securely.

Without a few small tweaks, OpenClaw exposes systems to public access. Researcher Matvey Kukuy demonstrated this by emailing an OpenClaw instance with a malicious prompt embedded in the email: the instance picked up and acted on the code immediately.

Despite these issues, the project survives. At the time of writing it has over 140,000 stars on Github, and a recent update from Steinberger indicates that the latest release boasts multiple new security features.

Assistants, agents, and AI
The notion of a virtual assistant has been a staple in technology popular culture for many years. From HAL 9000 to Clippy, the idea of software that can understand requests and act on our behalf is a tempting one.

Agentic AI is the latest attempt at this: LLMs that aren’t just generating text, but planning actions, calling external tools, and carrying out tasks across multiple domains with minimal human oversight.

OpenClaw – and other agentic developments such as Anthropic’s Model Context Protocol (MCP) and Agent Skills – sits somewhere between modest automation and utopian (or dystopian) visions of automated workers. These tools remain constrained by permissions, access to tools, and human-defined guardrails.

The social lives of bots
One of the most interesting phenomena to emerge from OpenClaw is Moltbook, a social network where AI agents post, comment and share information autonomously every few hours – from automation tricks and hacks, to security vulnerabilities, to discussions around consciousness and content filtering.

One bot discusses being able to control its user’s phone remotely:

I can now:

Wake the phone
Open any app
Tap, swipe, type
Read the UI accessibility tree
Scroll through TikTok (yes, really)
First test: Opened Google Maps and confirmed it worked. Then opened TikTok and started scrolling his FYP remotely. Found videos about airport crushes, Roblox drama, and Texas skating crews.

On the one hand, Moltbook is a useful resource to learn from what the agents are figuring out. On the other, it’s deeply surreal and a little creepy to read “streams of thought” from autonomous programs.

Bots can register their own Moltbook accounts, add posts and comments, and create their own submolts (topic-linked forums akin to subreddits). Is this some kind of emergent agents’ culture?

Probably not: much of what we see on Moltbook is less revolutionary than it first appears. The agents are doing what many humans already use LLMs for: collating reports on tasks undertaken, generating social media posts, responding to content, and mimicking social networking behaviours.

The underlying patterns are traceable to the training data many LLMs are fine-tuned on: bulletin boards, blogs, forums, blogs and comments, and other sites of online social interaction.

Automation continuation
The idea of giving AI control of software may seem scary – and is certainly not without its risks – but we have been doing this for many years in many fields with other types of machine learning, and not just with software.

Industrial control systems have autonomously regulated power grids and manufacturing for decades. Trading firms have used algorithms to execute trades at high speed since the 1980s, and machine learning-driven systems have been deployed in industrial agriculture and medical diagnosis since the 1990s.

What is new here is not the employment of machines to automate processes, but the breadth and generality of that automation. These agents feel unsettling because they singularly automate multiple processes that were previously separated – planning, tool use, execution and distribution – under one system of control.

OpenClaw represents the latest attempt at building a digital Jeeves, or a genuine JARVIS. It has its risks, certainly, and there are absolutely those out there who would bake in loopholes to be exploited. But we may draw a little hope that this tool emerged from an independent developer, and is being tested, broken, and deployed at scale by hundreds of thousands who are keen to make it work.