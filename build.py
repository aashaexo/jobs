import html, json
E = html.escape
FDE = json.load(open("fde_links.json"))
MORE = json.load(open("more_ats.json"))
MORE["fde"] = json.load(open("fde_all.json"))
for k, v in json.load(open("hyd.json")).items():
    MORE[k] += v
MORE_TITLE = {"fde": "All FDE roles", "swe": "More roles", "mkt": "More roles"}
def fd(path): return FDE[path]

# (company, logo, domain, line, [(title, location, url, remote)])
SECTIONS = [
 ("fde", "Forward Deployed", "Engineers who build with customers, on site or remote.", [
  ("OpenAI", "openai", "openai.com", "ChatGPT and the GPT models", [
   ("Forward Deployed Engineer, AI Infra", "San Francisco", fd("/jobs/openai/7472e486-0aa6-4f9d-86da-2105a42b2dce"), 0),
   ("Applied AI Engineer, Startups", "San Francisco, New York", fd("/jobs/openai/a49dc6f5-752e-4c4b-9e48-1e73d6981220"), 0),
   ("Forward Deployed Engineer, Life Sciences", "London", fd("/jobs/openai/d2ab1c9b-5c0c-4b43-a7c3-c9301854c023"), 0)]),
  ("Anthropic", "anthropic", "anthropic.com", "Makers of Claude", [
   ("Forward Deployed Engineer", "London, Paris", fd("/jobs/anthropic/5497409008"), 0),
   ("Staff Forward Deployed Engineer, Life Sciences", "San Francisco, New York", fd("/jobs/anthropic/5495262008"), 0),
   ("Applied AI Engineer, Commercial", "San Francisco", fd("/jobs/anthropic/5483945008"), 0)]),
  ("Cognition", "cognition", "cognition.ai", "Makers of Devin and Windsurf", [
   ("Forward Deployed Engineer", "London", fd("/jobs/cognition/818e3c35-d25b-4aec-a9e1-23cc8328d19c"), 0),
   ("Forward Deployed Engineer", "Dubai", fd("/jobs/cognition/3e6e7519-b71a-45e9-a913-4a17d8741688"), 1),
   ("Partner Deployed Engineer", "Europe", fd("/jobs/cognition/88d8cbd5-7288-439f-bf0f-cc07d567775b"), 0)]),
  ("Palantir", "palantir", "palantir.com", "Data platforms for big orgs", [
   ("Forward Deployed Software Engineer, US Gov", "Washington, DC", fd("/jobs/palantir/29630180-0f10-4826-801f-12e226d3c7f1"), 0),
   ("Forward Deployed Software Engineer, New Grad", "New York", fd("/jobs/palantir/66b495eb-aaf9-4bf9-a759-41854534add7"), 0),
   ("Deployment Strategist, US Gov", "New York", fd("/jobs/palantir/4775e970-ade8-4a0d-8145-9255dc4cbac9"), 0)]),
  ("Databricks", "databricks", "databricks.com", "Data and AI platform", [
   ("Senior Forward Deployed Engineer, Retail", "Atlanta, Austin", fd("/jobs/databricks/8971681002"), 0),
   ("Associate Forward Deployed Engineer", "Brazil", fd("/jobs/databricks/8686204002"), 1),
   ("Deployment Strategist, AMER Industries", "United States", fd("/jobs/databricks/8968108002"), 0)]),
  ("Mistral AI", "mistral", "mistral.ai", "Open AI models from Paris", [
   ("Applied AI Engineer", "London, Paris", fd("/jobs/mistral.ai/4afd26e3-0e10-42cf-ade5-b4d04ba30997"), 0),
   ("Applied AI Engineer, Prototyping", "New York", fd("/jobs/mistral.ai/b7384773-a966-48ef-a92c-b64b6f70fd90"), 0),
   ("Senior FDE, Machine Learning", "Paris", fd("/jobs/mistral.ai/8d8bfa51-122a-4a7a-bff0-197726ecfb7d"), 0)]),
  ("LangChain", "langchain", "langchain.com", "Tools to build AI agents", [
   ("Deployed Engineer, Early Career", "San Francisco", fd("/jobs/langchain/0f35c8e1-9318-411d-929b-04c60e6d8522"), 0),
   ("Deployed Architect", "United States", fd("/jobs/langchain/0a5dd30c-6da1-4095-bd96-b16f27eeb333"), 1),
   ("Deployed Engineer", "Singapore", fd("/jobs/langchain/c02afa2f-5544-411d-a4e2-8bdc199b0c53"), 1)]),
  ("ElevenLabs", "elevenlabs", "elevenlabs.io", "AI voice and audio", [
   ("Forward Deployed Engineer", "San Francisco, New York", fd("/jobs/elevenlabs/6c4c57c1-ec72-42ba-af3a-eb7aebbde2e6"), 1),
   ("Forward Deployed Engineer", "London", fd("/jobs/elevenlabs/2d0016e0-3cc2-4ec7-b164-bc2b83990fb6"), 1),
   ("Deployment Strategist, Public Sector", "United States", fd("/jobs/elevenlabs/7758cdc5-b5c9-4a5c-8c80-11678f7cba9d"), 1)]),
 ]),
 ("swe", "Software Engineering", "Build the product. Frontend, backend and infra.", [
  ("Vercel", "vercel", "vercel.com", "Cloud for web apps", [
   ("Software Engineer, AI Gateway", "San Francisco", "https://job-boards.greenhouse.io/vercel/jobs/5798406004", 0),
   ("Software Engineer, Agentic Infrastructure", "San Francisco, New York", "https://job-boards.greenhouse.io/vercel/jobs/6199608004", 0),
   ("Software Engineer, Backend", "San Francisco, New York", "https://job-boards.greenhouse.io/vercel/jobs/6195153004", 0)]),
  ("Supabase", "supabase", "supabase.com", "Open source Postgres backend", [
   ("Software Engineer, AI Tooling", "Anywhere", "https://jobs.ashbyhq.com/supabase/0055f731-cffa-4c74-9c00-8abfa579873d", 1),
   ("Software Engineer, Auth", "Anywhere", "https://jobs.ashbyhq.com/supabase/e569b7f7-fa8f-4139-86f6-4f52b456882d", 1),
   ("Software Engineer, Functions", "Anywhere", "https://jobs.ashbyhq.com/supabase/3ab0b926-c9b5-4197-aff2-88d5bf009e13", 1)]),
  ("Linear", "linear", "linear.app", "Issue tracking for teams", [
   ("Senior Product Engineer", "North America", "https://jobs.ashbyhq.com/linear/12f8f208-0b9c-4569-bb3d-41c8a197029e", 1),
   ("Senior Fullstack Engineer", "Europe", "https://jobs.ashbyhq.com/linear/d3bc1ced-3ce4-4086-a050-555055dbb1ff", 1),
   ("Senior Product Engineer, Applied AI", "North America", "https://jobs.ashbyhq.com/linear/b4a7764e-c680-4bdf-9956-dc78f2ca94d5", 1)]),
  ("Notion", "notion", "notion.so", "Docs, wikis and AI in one", [
   ("Software Engineer, Early Career (AI)", "San Francisco", "https://jobs.ashbyhq.com/notion/85947779-6b87-466a-98bc-30a640448c28", 0),
   ("Software Engineer, AI Connections", "San Francisco", "https://jobs.ashbyhq.com/notion/1fc309c8-da20-4ff2-84c7-8b863ece2b0a", 0),
   ("Software Engineer, Product Infrastructure", "San Francisco", "https://jobs.ashbyhq.com/notion/ca74504a-9b91-4ce3-b0df-97919b46e749", 0)]),
  ("Ramp", "ramp", "ramp.com", "Cards and spend for companies", [
   ("Software Engineer, Growth Platform", "New York", "https://jobs.ashbyhq.com/ramp/f5b60cf1-c0ec-42c1-89db-ece853e998ab", 0),
   ("Software Engineer, iOS", "New York", "https://jobs.ashbyhq.com/ramp/4859cd5e-f2a9-44d7-81f7-8bfc0e62369f", 0),
   ("Senior Backend Engineer", "New York", "https://jobs.ashbyhq.com/ramp/415997bf-a1c2-472d-ad54-04bd0d95259b", 0)]),
  ("Stripe", "stripe", "stripe.com", "Payments for the internet", [
   ("Backend Engineer, Core Technology", "US, Seattle, San Francisco", "https://stripe.com/jobs/search?gh_jid=6042172", 1),
   ("Backend Engineer, Developer Platform", "US, Canada", "https://stripe.com/jobs/search?gh_jid=7292520", 1)]),
  ("Mercury", "mercury", "mercury.com", "Banking for startups", [
   ("Senior Full-Stack Engineer", "US, Canada", "https://job-boards.greenhouse.io/mercury/jobs/6101151004", 1),
   ("Senior Software Engineer, AI", "US, Canada", "https://job-boards.greenhouse.io/mercury/jobs/5803347004", 1),
   ("Senior Infrastructure Engineer", "US, Canada", "https://job-boards.greenhouse.io/mercury/jobs/6221407004", 1)]),
  ("Resend", "resend", "resend.com", "Email API for developers", [
   ("Backend Engineer", "Americas", "https://jobs.ashbyhq.com/resend/df2fe05d-87ca-4e87-a66d-50bb2c9c4859", 1),
   ("Backend Engineer", "Europe", "https://jobs.ashbyhq.com/resend/6589bee8-3ec9-4620-90b6-890b23464c4d", 1)]),
 ]),
 ("mkt", "Marketing", "Growth, content, brand and community.", [
  ("Perplexity", "perplexity", "perplexity.ai", "AI answer engine", [
   ("Social Media Manager", "San Francisco", "https://jobs.ashbyhq.com/Perplexity/9740bc68-7297-4d69-ae54-3be81ae3745a", 0),
   ("Product Marketing Manager", "San Francisco", "https://jobs.ashbyhq.com/Perplexity/5ec96ca1-319a-4b85-99ce-e06629099cf9", 0),
   ("Field Marketing Manager", "San Francisco", "https://jobs.ashbyhq.com/Perplexity/d7e05546-4d42-4f1a-8ccd-c95d2519f5f6", 0)]),
  ("Lovable", "lovable", "lovable.dev", "Build apps by chatting", [
   ("Product Marketing Manager, Growth", "London", "https://jobs.ashbyhq.com/lovable/b346e4d6-f082-4428-bb60-ce4961108dfd", 0),
   ("Performance Marketer, Paid Social", "London", "https://jobs.ashbyhq.com/lovable/3636e123-2f93-4605-adce-a89af78ed4fd", 0)]),
  ("Figma", "figma", "figma.com", "Design tool for teams", [
   ("Content Strategist", "San Francisco, New York", "https://boards.greenhouse.io/figma/jobs/6282461004?gh_jid=6282461004", 0),
   ("Growth Marketing Manager, Figma Weave", "New York", "https://boards.greenhouse.io/figma/jobs/6278330004?gh_jid=6278330004", 0)]),
  ("n8n", "n8n", "n8n.io", "Workflow automation with AI", [
   ("Content Marketing Manager", "Europe", "https://jobs.ashbyhq.com/n8n/df0b781c-f796-403c-809f-257fc6976d68", 1),
   ("Head of Product Marketing", "US East Coast", "https://jobs.ashbyhq.com/n8n/4ff9131b-5a83-4590-8231-022a17d211f6", 1),
   ("Field Marketing Manager", "United States", "https://jobs.ashbyhq.com/n8n/569612ef-9772-4351-9ea7-56c359225301", 1)]),
  ("Webflow", "webflow", "webflow.com", "Build sites without code", [
   ("Senior Community Manager", "United States", "https://jobs.ashbyhq.com/webflow/65591716-6e82-4827-bfc4-9d83f7e06696", 1),
   ("Content Strategy Lead", "United States", "https://jobs.ashbyhq.com/webflow/ce8bcedb-ba19-4003-abe1-c69829d67160", 1),
   ("Brand Strategist", "United States", "https://jobs.ashbyhq.com/webflow/143f7cf9-9065-473b-a4ed-c52fc33a08fe", 1)]),
  ("Harvey", "harvey", "harvey.ai", "AI for law firms", [
   ("Senior Product Marketing Manager", "San Francisco", "https://jobs.ashbyhq.com/harvey/08bf31a9-9e6d-4fa0-b552-a55e68915a71", 0),
   ("Creative Director, Social Video", "San Francisco", "https://jobs.ashbyhq.com/harvey/27c345f8-e664-40be-a50c-e494cd158fbd", 0),
   ("Field Marketing Manager", "Chicago", "https://jobs.ashbyhq.com/harvey/c8a58117-489a-4797-8ea7-bb383cd7815b", 0)]),
  ("Pika", "pika", "pika.art", "AI video for creators", [
   ("Head of Growth", "Palo Alto", "https://jobs.ashbyhq.com/pika/ab076a0a-8abc-4110-a0ab-a56e276ac891", 0),
   ("Community Manager", "United States", "https://jobs.ashbyhq.com/pika/3d0094fc-aa9c-47a2-95e9-f60c0a190993", 1)]),
  ("Replit", "replit", "replit.com", "Build and ship apps with AI", [
   ("Senior Field and Event Marketing Manager", "United States", "https://jobs.ashbyhq.com/replit/673adeda-0d98-47a2-b737-071b2382d86b", 1),
   ("Social Media Content Strategist", "Foster City, CA", "https://jobs.ashbyhq.com/replit/28a86e74-7c8e-48e5-971f-2aaac6a2e420", 0)]),
 ]),
]

# Remote job guide, based on Foxy's article on X
GUIDE_GROUPS = [
 ("Big remote boards", "Start here. Lots of full time remote roles.", [
  ("We Work Remotely", "weworkremotely.com", "One of the biggest remote boards"),
  ("Remote OK", "remoteok.com", "High volume, often shows pay"),
  ("Remotive", "remotive.com", "Curated roles in tech and ops"),
  ("FlexJobs", "flexjobs.com", "Paid, but listings are checked"),
  ("Working Nomads", "workingnomads.com", "Pulls jobs from many boards"),
  ("Himalayas", "himalayas.app", "Clean search with pay and time zone"),
  ("JustRemote", "justremote.co", "Simple board for dev and design"),
  ("Jobspresso", "jobspresso.co", "Small and curated"),
  ("NoDesk", "nodesk.co", "Jobs plus guides for remote work"),
  ("SkipTheDrive", "skipthedrive.com", "Backup board with a daily list"),
  ("Jobgether", "jobgether.com", "Matches your profile to roles"),
  ("4dayweek", "4dayweek.io", "Teams with a shorter week")]),
 ("Startups and tech", "For early teams and tech roles.", [
  ("Wellfound", "wellfound.com", "Startup jobs, once AngelList"),
  ("LinkedIn Jobs", "linkedin.com/jobs/remote-jobs", "Biggest search, use tight filters"),
  ("Welcome to the Jungle", "welcometothejungle.com", "Tech roles in the US, UK and EU"),
  ("Built In", "builtin.com/jobs/remote", "US startups and scale ups"),
  ("Cutshort", "cutshort.io", "India first, companies reach out"),
  ("Landing.jobs", "landing.jobs", "Tech roles with an EU base"),
  ("Dynamite Jobs", "dynamitejobs.com", "Marketing, writing and ops"),
  ("PowerToFly", "powertofly.com", "Focus on women in tech"),
  ("Torre", "torre.ai", "Build a profile, get matched")]),
 ("Vetted networks", "Pass a test once, then get matched.", [
  ("Arc", "arc.dev", "Remote devs with US and EU teams"),
  ("Turing", "turing.com", "Tests first, then placements"),
  ("Toptal", "toptal.com", "Hard to get in, high rates"),
  ("Flexiple", "flexiple.com", "Devs and designers"),
  ("Lemon.io", "lemon.io", "Devs matched with startups")]),
 ("Freelance and creative", "For gigs, contracts and design work.", [
  ("Upwork", "upwork.com", "Main freelance market"),
  ("Contra", "contra.com", "No cut from your rate"),
  ("Freelancer", "freelancer.com", "Bids and contests"),
  ("Hubstaff Talent", "hubstafftalent.net", "Free for both sides"),
  ("Authentic Jobs", "authenticjobs.com", "Design and web work"),
  ("Dribbble Jobs", "dribbble.com/jobs", "Product and brand design")]),
 ("Crypto", "Web3 roles. Check twice before you apply.", [
  ("CryptoJobsList", "cryptojobslist.com", "One of the largest web3 lists"),
  ("web3.career", "web3.career", "High volume web3 board"),
  ("Cryptocurrency Jobs", "cryptocurrencyjobs.co", "Curated and long running"),
  ("Remote3", "remote3.co", "Remote web3 roles"),
  ("Crypto.jobs", "crypto.jobs", "Role and location filters"),
  ("Bankless Jobs", "bankless.com/jobs", "Roles from Bankless partners"),
  ("a16z Jobs", "jobs.a16z.com", "a16z portfolio companies"),
  ("Solana Jobs", "jobs.solana.com/jobs", "Teams building on Solana")]),
]
RED_FLAGS = ["An offer before any interview", "You must buy gear from their vendor", "A check you deposit and send back",
             "A recruiter only on Telegram or WhatsApp", "A test that asks for your wallet or seed phrase", "A company URL with a typo"]
CHECKS = ["The careers page is on the real domain", "The recruiter email matches that domain",
          "The company has a real LinkedIn page", "Never share bank logins, ID or wallet seeds"]

ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M5 11 11 5M6 5h5v5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def job_row(t, loc, url, remote):
    tag = '<span class="tag">Remote</span>' if remote else ''
    return (f'<a class="job" href="{E(url)}" target="_blank" rel="noopener"><span class="jt">{E(t)}</span>'
            f'<span class="jl">{E(loc)}{tag}</span><span class="ar">{ARROW}</span></a>')

def company(c):
    name, logo, dom, line, jobs = c
    return (f'<article class="co"><header><img src="img/{logo}.png" alt="" width="36" height="36" loading="lazy">'
            f'<div><h3>{E(name)}</h3><p>{E(line)}</p></div>'
            f'<a class="site" href="https://{dom}" target="_blank" rel="noopener">{E(dom)}</a></header>'
            f'<div class="jobs">{"".join(job_row(*j) for j in jobs)}</div></article>')

def guide():
    n = sum(len(g[2]) for g in GUIDE_GROUPS)
    out = [f'<div class="intro"><p>Job boards are one of the easiest ways to land a remote job. '
           f'Here are {n} of the best, sorted by what you want. Bookmark it.</p>'
           f'<p class="src">Based on <a href="https://x.com/FoxyhitsW/status/2129129112963043563" target="_blank" rel="noopener">this article by Foxy</a></p></div>']
    for title, sub, sites in GUIDE_GROUPS:
        cards = "".join(f'<a class="site-card" href="https://{E(u)}" target="_blank" rel="noopener"><b>{E(s)}</b>'
                        f'<span>{E(d)}</span><i>{E(u.split("/")[0])}</i></a>' for s, u, d in sites)
        out.append(f'<section class="grp"><h3>{E(title)}</h3><p>{E(sub)}</p><div class="sites">{cards}</div></section>')
    li = lambda xs: "".join(f"<li>{E(x)}</li>" for x in xs)
    out.append(f'<section class="grp"><h3>Spot a scam</h3><p>A real company will never ask you to pay to get hired.</p>'
               f'<div class="scam"><div class="box"><h4>Walk away if you see</h4><ul class="no">{li(RED_FLAGS)}</ul></div>'
               f'<div class="box"><h4>Check before you apply</h4><ul class="yes">{li(CHECKS)}</ul></div></div>'
               f'<p class="end">If it feels rushed, it probably is. There will be another job tomorrow.</p></section>')
    return "".join(out)

def row(t, co, loc, url, remote, kind=""):
    tag = ('<span class="tag">Remote</span>' if remote else '') + (f'<span class="tag">{E(kind)}</span>' if kind else '')
    return (f'<a class="row" href="{E(url)}" target="_blank" rel="noopener" data-r="{remote}"><span class="mono">{E(co[:1].upper())}</span>'
            f'<span class="rt"><span class="jt">{E(t)}</span><span class="jl">{E(co)}<i>·</i>{E(loc)}{tag}</span></span><span class="ar">{ARROW}</span></a>')

def more(key):
    rows = MORE[key]
    return (f'<section class="more"><div class="mh"><h3>{MORE_TITLE[key]} <em>{len(rows)}</em></h3>'
            f'<div class="tools"><input class="q" placeholder="Search" autocomplete="off">'
            f'<button class="chip rm" type="button">Remote only</button></div></div>'
            f'<div class="list">{"".join(row(*r) for r in rows)}<p class="empty" hidden>No roles match.</p></div></section>')

nav, panels = [], []
for key, title, sub, cos in SECTIONS:
    count = sum(len(c[4]) for c in cos) + len(MORE[key])
    nav.append(f'<button class="nl" data-s="{key}"><span>{E(title)}</span><em>{count}</em></button>')
    panels.append(f'<section class="panel" data-s="{key}" hidden><div class="ph"><h2>{E(title)}</h2><p>{E(sub)}</p></div>'
                  f'<div class="cos">{"".join(company(c) for c in cos)}</div>{more(key)}</section>')
n_sites = sum(len(g[2]) for g in GUIDE_GROUPS)
nav.append(f'<button class="nl" data-s="guide"><span>Remote Job Guide</span><em>{n_sites}</em></button>')
panels.append(f'<section class="panel" data-s="guide" hidden><div class="ph"><h2>Remote Job Guide</h2>'
              f'<p>Where to look and what to avoid.</p></div>{guide()}</section>')

tpl = open("template.html").read()
open("index.html", "w").write(tpl.replace("{{NAV}}", "".join(nav)).replace("{{PANELS}}", "".join(panels)))
print("ok", len(SECTIONS), "sections")
