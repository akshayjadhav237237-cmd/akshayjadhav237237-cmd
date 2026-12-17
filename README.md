<!--
  Profile README · design notes
  - Every visual is a generated SVG in /assets with dark + light variants (via <picture>), matching the viewer's GitHub theme.
  - Type is Space Grotesk / Inter / JetBrains Mono, converted to vector outlines so it renders identically everywhere.
  - One brand accent (#FF6B2B, from the original banner) on GitHub's native canvas colours.
  - Animations never gate content and switch off under prefers-reduced-motion.
  - Edit the CONTENT section of scripts/build_assets.py and re-run it; don't hand-edit the SVGs.
-->

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg"><source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg"><img src="./assets/hero-dark.svg" width="100%" alt="Akshay Jadhav. 2× ICPC 2026, B.Tech CSE at Pimpri Chinchwad University, NASA AI/ML Analysis Working Group contributor. Builds agentic AI systems, civic tech for India, full-stack PWAs, open-source communities."></picture>

<br><br>

<a href="https://akshay-planet.vercel.app/"><img src="https://raw.githubusercontent.com/akshayjadhav237237-cmd/Portfolio_/main/public/favicon.svg" alt="Portfolio" width="18" height="18" align="absmiddle"> <b>PORTFOLIO</b></a>
<a href="https://www.linkedin.com/in/akshay-jadhav-9121471b9"><img src="https://img.shields.io/badge/LinkedIn-161b22?style=for-the-badge&logo=linkedin&logoColor=ff6b2b" alt="LinkedIn"></a>
<a href="https://x.com/_AkshayJadhav_"><img src="https://img.shields.io/badge/X-161b22?style=for-the-badge&logo=x&logoColor=ff6b2b" alt="X (Twitter)"></a>
<a href="https://leetcode.com/u/Akshay237237/"><img src="https://img.shields.io/badge/LeetCode-161b22?style=for-the-badge&logo=leetcode&logoColor=ff6b2b" alt="LeetCode"></a>
<a href="mailto:akshayjadhav237237@gmail.com"><img src="https://img.shields.io/badge/Email-161b22?style=for-the-badge&logo=gmail&logoColor=ff6b2b" alt="Email"></a>

</div>

<br>

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/h-about-dark.svg"><source media="(prefers-color-scheme: light)" srcset="./assets/h-about-light.svg"><img src="./assets/h-about-dark.svg" width="100%" alt="About"></picture></h3>

I'm a second-year Computer Science Engineering student at **Pimpri Chinchwad University, Pune**, and I run on one belief: **learn by leading, build by doing.** My days are split between shipping software and building technical communities.

I thrive on high-stakes problem solving. My team **HACK-2-WIN** finished **4th globally** at the ICPC RSU Intercontinental Invitational 2026, and across 10+ hackathons I've placed **Top 10** at ENNOVATE'X and at the OpenAI DevDay Exchange Metro Hackathon. I contribute to **NASA's AI/ML Analysis Working Group** and completed a research winter school at **IISc Bengaluru**. Lately I'm building agentic AI systems and civic tech for India.

```ts
const akshay = {
  basedIn:   "Pune, India · IST (UTC+5:30)",
  studying:  ["B.Tech CSE @ Pimpri Chinchwad University (2025–29)",
              "B.Sc. Computer Science @ University of the People (2026–30)"],
  now:       ["NASA AI/ML Analysis Working Group", "Kotlin User Group Pune · technical team"],
  building:  ["agentic AI systems", "civic tech for India", "full-stack PWAs"],
  compete:   ["ICPC · Team HACK-2-WIN", "10+ hackathons", "DSA on Codeforces & LeetCode"],
  languages: ["C++", "Java", "Python", "TypeScript"],
  offline:   ["tinkering with local LLMs", "chess", "gym by 07:15"],
};
```

<br>

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/h-experience-dark.svg"><source media="(prefers-color-scheme: light)" srcset="./assets/h-experience-light.svg"><img src="./assets/h-experience-dark.svg" width="100%" alt="Experience"></picture></h3>

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/experience-dark.svg"><source media="(prefers-color-scheme: light)" srcset="./assets/experience-light.svg"><img src="./assets/experience-dark.svg" width="100%" alt="Leadership &amp; Community: AI/ML Analysis Working Group, NASA · Open Science Data Repositories (NOV 2025 to present); Member, Technical Team, Kotlin User Group Pune (OCT 2026 to present); Core Member, Google ELP Pune Circle (APR – AUG 2026); Head of Operations, C-Cell, Pimpri Chinchwad University (APR – AUG 2026); Technical Co-Lead, AWS DevSecOps User Group Pune (OCT 2025 – MAR 2026). Open Source &amp; Mentoring: Project Mentor, Elite Coders Winter of Code '26 (DEC 2025 – APR 2026); Project Mentor, Kharagpur Winter of Code · KOSS (DEC 2025 – FEB 2026); Campus Lead, Open Source Connect (DEC 2025 – MAR 2026); Contributor, Nexus Spring of Code (APR – JUL 2026); Google Student Ambassador, Google · PCU campus (SEP 2025 – SEP 2026)."></picture>

<details>
<summary><b>More roles &amp; programs</b></summary>
<br>

- **Chapter Co-Lead**, Microsoft Learn Student Ambassadors · PCU chapter
- **Student Ambassador**, LetsUpgrade · Oct 2025 – Sep 2026
- **Open Source Contributor**, Elite Coders Winter of Code '26
- **Developer programs:** NVIDIA Developer Program, NVIDIA 6G Developer Program, Google Developer Program, Microsoft 365 Developer Program
- **Communities:** AWS User Group Pune, GDG Cloud Pune, GDG Cloud Mumbai
- **Learning:** Introduction to Operating Systems specialization (Codio · Coursera), Google Cloud Gen AI Academy APAC 2026, McKinsey.org Forward Program, IISc Online Winter School in Physics, Google The Big Code 2026, and 26 certifications in total

</details>

<br>

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/h-work-dark.svg"><source media="(prefers-color-scheme: light)" srcset="./assets/h-work-light.svg"><img src="./assets/h-work-dark.svg" width="100%" alt="Selected work"></picture></h3>

<p>
  <a href="https://github.com/akshayjadhav237237-cmd/Hush-Agent"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/project-hush-dark.svg"><source media="(prefers-color-scheme: light)" srcset="./assets/project-hush-light.svg"><img src="./assets/project-hush-dark.svg" width="49%" alt="Hush Agent: Autonomous Windows desktop agent run by Gemma 4. It orchestrates Claude, Gemini and Antigravity, and speaks up only when a human must decide."></picture></a>
  <a href="https://github.com/akshayjadhav237237-cmd/DispatchAi"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/project-dispatchai-dark.svg"><source media="(prefers-color-scheme: light)" srcset="./assets/project-dispatchai-light.svg"><img src="./assets/project-dispatchai-dark.svg" width="49%" alt="DispatchAI: Automatic crash detection: ESP32 sensors trigger AI triage in 1.8 s, and 112 dispatch gets GPS and an injury prediction before anyone calls."></picture></a>
  <a href="https://github.com/akshayjadhav237237-cmd/CivicaX"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/project-civicax-dark.svg"><source media="(prefers-color-scheme: light)" srcset="./assets/project-civicax-light.svg"><img src="./assets/project-civicax-dark.svg" width="49%" alt="CivicaX: Flood early-warning command centre. NASA GPM rainfall and SMAP soil data feed Manning's equation to send hyperlocal alerts before water arrives."></picture></a>
  <a href="https://github.com/akshayjadhav237237-cmd/Clearbreath"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/project-clearbreath-dark.svg"><source media="(prefers-color-scheme: light)" srcset="./assets/project-clearbreath-light.svg"><img src="./assets/project-clearbreath-dark.svg" width="49%" alt="Clearbreath: GenAI air-quality advisor for smog season: 24-hour ventilation plans and PM2.5 dose modelling, in English and Hindi. 419 tests, ~98% coverage."></picture></a>
  <a href="https://github.com/akshayjadhav237237-cmd/Chunav-Saathi"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/project-chunav-dark.svg"><source media="(prefers-color-scheme: light)" srcset="./assets/project-chunav-light.svg"><img src="./assets/project-chunav-dark.svg" width="49%" alt="Chunav Saathi: Election-education app for rural voters in Marathi, Hindi and English, with a realistic EVM simulator. Works offline, WCAG 2.1 AA."></picture></a>
  <a href="https://github.com/akshayjadhav237237-cmd/Prakriti"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/project-prakriti-dark.svg"><source media="(prefers-color-scheme: light)" srcset="./assets/project-prakriti-light.svg"><img src="./assets/project-prakriti-dark.svg" width="49%" alt="Prakriti: Proactive carbon budgets for urban India: weekly CO₂ envelopes, Gemini receipt OCR and real CPCB / ARAI emission factors."></picture></a>
</p>

<p align="center"><sub><b>Live:</b>
<a href="https://akshayjadhav237237-cmd.github.io/hush-agent/">Hush Agent</a> ·
<a href="https://dispatchai-kappa.vercel.app">DispatchAI</a> ·
<a href="https://civicax-indol.vercel.app">CivicaX</a> ·
<a href="https://clearbreath-omega.vercel.app">Clearbreath</a> ·
<a href="https://chunav-saathi-mocha.vercel.app">Chunav Saathi</a> ·
<a href="https://prakriti-carbon.vercel.app">Prakriti</a>
</sub></p>

<details>
<summary><b>More projects</b></summary>
<br>

| Project | What it is | Built with |
| :-- | :-- | :-- |
| [**Grabit**](https://github.com/akshayjadhav237237-cmd/Grabit) | Peer-to-peer equipment rental marketplace. I'm the co-founder; the pitch placed Top 10 at ENNOVATE'X 2026. | React Native, Expo, TypeScript |
| [**Sanjeevani**](https://github.com/akshayjadhav237237-cmd/Sanjeevani) | AI emergency-healthcare platform: one-tap SOS, live hospital discovery and an AI symptom assistant. | Next.js, Groq, Llama 3.1 |
| [**SpendSense**](https://github.com/akshayjadhav237237-cmd/spend-sense-v1.1) | Personal finance PWA with Supabase sync, partial repayments and receipt scanning. | React, Tailwind, Supabase |

</details>

<br>

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/h-recognition-dark.svg"><source media="(prefers-color-scheme: light)" srcset="./assets/h-recognition-light.svg"><img src="./assets/h-recognition-dark.svg" width="100%" alt="Recognition"></picture></h3>

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/recognition-dark.svg"><source media="(prefers-color-scheme: light)" srcset="./assets/recognition-light.svg"><img src="./assets/recognition-dark.svg" width="100%" alt="#4 in the ICPC RSU Intercontinental Programming Contest 2026 with Team HACK-2-WIN. HM: ICPC Greece CPC Online (2026 · honorable mention). Finalist: USAII Global AI Hackathon (2026 · undergraduate). Top 10: OpenAI DevDay Exchange Metro Hackathon (hush agent · 250+ builders). Top 10: ENNOVATE'X (2026 · of 200+ · grabit). Top 100: PST × Replit Hackathon (global finalist). Top 500: Elite Coders Summer of Code (2026 · of 13,000+)."></picture>

<details>
<summary><b>Full list</b></summary>
<br>

| Result | Event | Context |
| :-- | :-- | :-- |
| **4th globally** | ICPC RSU Intercontinental Invitational 2026 | Team HACK-2-WIN, 6 problems solved |
| **Honorable mention** | ICPC Greece CPC Online 2026 | |
| **Finalist** | USAII Global AI Hackathon 2026 | Undergraduate level |
| **Top 10** | OpenAI DevDay Exchange Community Metro Hackathon, Pune | Built *Hush Agent* among 250+ builders |
| **Top 10 · Excellence Award** | ENNOVATE'X 2026 | Out of 200+; pitched *Grabit* |
| **Top 100 global finalist** | PST × Replit Hackathon | |
| **Top 500** | Elite Coders Summer of Code 2026 | Out of 13,000+ participants |
| **Top 15k global rank** | Google The Big Code 2026 | |
| **Speaker** | Google Developer Groups | Data analysis pipelines on NASA OSDR |

</details>

<br>

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/h-stack-dark.svg"><source media="(prefers-color-scheme: light)" srcset="./assets/h-stack-light.svg"><img src="./assets/h-stack-dark.svg" width="100%" alt="Stack"></picture></h3>

| | |
| :-- | :-- |
| **Languages** | <img src="https://skillicons.dev/icons?i=cpp,java,py,ts,js&theme=dark" height="40" alt="C++, Java, Python, TypeScript, JavaScript"> |
| **Frontend** | <img src="https://skillicons.dev/icons?i=react,nextjs,tailwind,vite&theme=dark" height="40" alt="React, Next.js, Tailwind CSS, Vite"> |
| **Backend &amp; cloud** | <img src="https://skillicons.dev/icons?i=nodejs,express,postgres,supabase,firebase,gcp,aws,docker&theme=dark" height="40" alt="Node.js, Express, PostgreSQL, Supabase, Firebase, Google Cloud, AWS, Docker"> |
| **AI** | Gemini · Claude · Gemma · Llama (Groq) · Model Context Protocol · n8n |
| **Tools** | <img src="https://skillicons.dev/icons?i=git,github,linux,vscode,figma,postman&theme=dark" height="40" alt="Git, GitHub, Linux, VS Code, Figma, Postman"> |

<br>

<h3><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/h-activity-dark.svg"><source media="(prefers-color-scheme: light)" srcset="./assets/h-activity-light.svg"><img src="./assets/h-activity-dark.svg" width="100%" alt="Activity"></picture></h3>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=akshayjadhav237237-cmd&hide_border=true&border_radius=16&background=161B22&stroke=30363D&ring=FF6B2B&fire=FF6B2B&currStreakNum=F0F3F6&sideNums=F0F3F6&currStreakLabel=FF6B2B&sideLabels=9198A1&dates=9198A1">
  <source media="(prefers-color-scheme: light)" srcset="https://streak-stats.demolab.com/?user=akshayjadhav237237-cmd&hide_border=true&border_radius=16&background=F6F8FA&stroke=D1D9E0&ring=E0531A&fire=E0531A&currStreakNum=1F2328&sideNums=1F2328&currStreakLabel=E0531A&sideLabels=59636E&dates=59636E">
  <img src="https://streak-stats.demolab.com/?user=akshayjadhav237237-cmd&hide_border=true&border_radius=16&background=161B22&stroke=30363D&ring=FF6B2B&fire=FF6B2B&currStreakNum=F0F3F6&sideNums=F0F3F6&currStreakLabel=FF6B2B&sideLabels=9198A1&dates=9198A1" width="100%" alt="GitHub contribution streak for akshayjadhav237237-cmd">
</picture>

<br><br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/akshayjadhav237237-cmd/akshayjadhav237237-cmd/output/github-contribution-grid-snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/akshayjadhav237237-cmd/akshayjadhav237237-cmd/output/github-contribution-grid-snake.svg">
  <img src="https://raw.githubusercontent.com/akshayjadhav237237-cmd/akshayjadhav237237-cmd/output/github-contribution-grid-snake.svg" width="100%" alt="Snake animation eating the GitHub contribution grid">
</picture>

<sub>The snake is regenerated every 12 hours by GitHub Actions, in the profile's orange palette.</sub>

</div>

<br>

<details>
<summary><b>A day in the loop</b></summary>
<br>

| Time (IST) | Focus |
| :-- | :-- |
| `07:15 – 08:30` | Gym and conditioning |
| `09:00 – 15:00` | Computer Engineering lectures and labs at PCU |
| `15:30 – 18:30` | Algorithms and competitive programming |
| `19:00 – 23:30` | Shipping products, community work and agentic-AI research |

</details>

<details>
<summary><b>Setup</b></summary>
<br>

- **OS:** Ubuntu and WSL2
- **Editors:** VS Code, Cursor and Windsurf with high-contrast Material themes
- **Shell:** Zsh with Oh My Zsh
- **Soundtrack:** synthwave and lo-fi

</details>

<br>

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg"><source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg"><img src="./assets/footer-dark.svg" width="100%" alt="Learn by leading. Build by doing."></picture>

<a href="https://github.com/akshayjadhav237237-cmd"><img src="https://visitor-badge.laobi.icu/badge?page_id=akshayjadhav237237-cmd&left_color=%23161b22&right_color=%23ff6b2b" alt="Profile views"></a>

<sub>Content licensed under <a href="LICENSE">Apache 2.0</a> · <a href="CODE_OF_CONDUCT.md">Code of Conduct</a></sub>

</div>
