<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="Joseph Meadowcroft — Full-stack & mobile engineer, CS @ University of Bristol" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://git.io/typing-svg"><img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=18&duration=2800&pause=1200&color=14B8A6&center=true&vCenter=true&width=620&lines=Full-stack+%26+mobile+engineer;Shipping+React+Native+apps+to+iOS+%26+Android;CS+%40+University+of+Bristol+%C2%B7+1st-class+average;Looking+for+SWE+internships+%E2%80%94+summer+2027" alt="Full-stack & mobile engineer · Shipping React Native apps to iOS & Android · CS @ University of Bristol · Looking for SWE internships, summer 2027"></a>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/joseph-meadowcroft-1430a42ba"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:joseph.meadowcroft23@gmail.com"><img src="https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
  <img src="https://img.shields.io/badge/Based_in-London,_UK-0F172A?style=for-the-badge" alt="Based in London, UK">
</p>

## Hi, I'm Joseph 👋

I'm a penultimate-year Computer Science student at the **University of Bristol** who builds full-stack and mobile apps end to end. I like real-time problems that have to *feel* simple to the person using them. My current solo project, **Assassins**, keeps every player's phone in sync through a transaction-guarded Firestore state machine.

Alongside my degree I review AI-generated code at **DataAnnotation**, which has made me fussy about correctness, readability and tests. I use AI tools every day, and I check what they produce.

🔭 **Open to:** software engineering internships, June–September 2027

```ts
const joseph = {
  studying:   "BSc Computer Science @ University of Bristol (1st-class average)",
  location:   "London, UK",
  building:   "Assassins: a real-time multiplayer game for iOS & Android",
  languages:  ["TypeScript", "JavaScript", "Python", "Java", "Go", "C#"],
  stack:      ["React", "React Native", "Expo", "Vite", "Tailwind", "Firebase", "AWS"],
  thisYear:   ["Algorithms & Data", "Computer Systems", "Programming Languages & Computation"],
  offKeyboard: ["producing house & UKG", "DJing club nights", "tutoring GCSE & A Level maths"],
} as const;
```

<img src="assets/divider.svg" width="100%" alt="">

## 🛠️ Tech stack

<p align="left">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=ts,js,py,java,go,cs,html,css,react,vite,tailwind,nodejs,express,firebase,aws,unity,git,bash&perline=9&theme=dark">
    <img alt="TypeScript, JavaScript, Python, Java, Go, C#, HTML, CSS, React, Vite, Tailwind, Node.js, Express, Firebase, AWS, Unity, Git, Bash" src="https://skillicons.dev/icons?i=ts,js,py,java,go,cs,html,css,react,vite,tailwind,nodejs,express,firebase,aws,unity,git,bash&perline=9&theme=light">
  </picture>
</p>

<img src="assets/divider.svg" width="100%" alt="">

## 🚀 Featured projects

<table>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/josephmeadowcroft/assassins-showcase">Assassins</a></h3>
      <sub>📱 Real-time multiplayer mobile game · iOS &amp; Android · Solo</sub>
      <p>A social deduction game for people living together, playtested by my housemates over multi-day rounds. A transaction-guarded Firestore state machine keeps every phone in sync and resolves concurrent phase changes. Role dealing, vote counting and win detection run in <b>7 Cloud Functions</b> behind security rules, so nobody can cheat by tampering with the client.</p>
      <p><code>React Native</code> <code>Expo</code> <code>Firebase</code> <code>Cloud Functions</code> · <b>64 tests</b>, including a full simulated game</p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/josephmeadowcroft/sherpa">Sherpa</a></h3>
      <sub>🤖 AI career assistant · Google AI Student Hackathon 2026 · Team of 6</sub>
      <p>Built and shipped in a single day at Google's London office, after being selected as one of ~50 students from ~1,000 applicants. I built the CV analysis, application tracking and next-step recommendation features, then pitched the app to senior Google engineers.</p>
      <p><code>TypeScript</code> <code>React</code> <code>Vite</code> <code>Express</code> <code>Gemini API</code> <code>Firebase</code></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>BLINK 🏆</h3>
      <sub>🎮 Webcam-controlled horror game · Bristol CSS Game Jam 2026 · Team of 3</sub>
      <p><b>Won Best Overall and the Trackr Innovation Award.</b> Your real blinks skip the game world forward: a Python sidecar detects blinks with MediaPipe and OpenCV and streams them to Unity over UDP at 30 Hz. Built in 24 hours.</p>
      <p><code>Unity</code> <code>C#</code> <code>Python</code> <code>MediaPipe</code> <code>OpenCV</code></p>
    </td>
    <td width="50%" valign="top">
      <h3>Game of Life: Parallel &amp; Distributed</h3>
      <sub>⚙️ Systems · Go · Team of 2</sub>
      <p>Conway's Game of Life built two ways: a parallel engine on a pool of worker goroutines, and a distributed broker/worker system over RPC with nodes hosted on AWS. Double buffering cut memory allocation by <b>80%</b>, and the final engine is <b>~7× faster</b> than the first serial version.</p>
      <p><code>Go</code> <code>RPC</code> <code>AWS</code> <code>Bash</code> <code>Python</code> · code available on request</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Scotland Yard AI</h3>
      <sub>♟️ Game-playing AI · Java · Team of 2</sub>
      <p>An AI for the Scotland Yard board game using minimax with alpha-beta pruning and iterative deepening. It searches 3 plies ahead across a 199-node transport graph and always moves within the turn timeout.</p>
      <p><code>Java</code> <code>Minimax</code> <code>Alpha-beta pruning</code> · code available on request</p>
    </td>
    <td width="50%" valign="top">
      <h3>Flood Alert &amp; Action Engine</h3>
      <sub>🌊 Year-long Software Engineering Project · Team of 5 · In progress</sub>
      <p>A University of Bristol team project building flood-alert software for a real external client.</p>
      <p><i>In progress, 2026–27</i></p>
    </td>
  </tr>
</table>

<img src="assets/divider.svg" width="100%" alt="">

## 🏅 Highlights

- 🏆 **Best Overall + Trackr Innovation Award**, Bristol CSS Game Jam 2026 (£500 prize)
- 🎯 **Selected for the Google AI Student Hackathon 2026**: ~50 students chosen from ~1,000 applicants
- 🎓 **1st in every Year 1 module** at Bristol: 78% average, 91% in Computer Architecture
- 🔍 **AI Code Reviewer @ DataAnnotation** (May 2026–present): I evaluate AI-generated Python, JavaScript, Go and more for correctness, efficiency and readability

## 📡 Recent activity

<!--RECENT_ACTIVITY:START-->
_The first update appears once the GitHub Action has run._
<!--RECENT_ACTIVITY:END-->

<sub>This section is refreshed every 6 hours by a small GitHub Action I wrote: <a href="scripts/update_activity.py"><code>scripts/update_activity.py</code></a>.</sub>

<img src="assets/divider.svg" width="100%" alt="">

## 🎧 Off the keyboard

I produce my own house and UKG tracks and vocal remixes, and I DJ and organise club nights. Several have sold out, and I've played for crowds of 300+. I've also tutored GCSE and A Level Maths and Science since 2023, so explaining technical ideas clearly is something I've practised a lot.

<p align="center"><sub>The banner and dividers are hand-made SVGs, and the activity feed is a homemade Action. Everything is in this repo.</sub></p>
