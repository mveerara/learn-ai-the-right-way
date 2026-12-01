# Course 0 · Lesson 6: Git: commit, push and pull
from content_common import *
from deckkit import icon, tiles, bullets
K.IC.update({
 'save':  f'<path d="M22 18h64l14 14v70H22z" {S}/><path d="M38 18v26h40V18M38 102V70h44v32" {S}/>',
 'cloud': f'<path d="M34 90h56a22 22 0 0 0 0-44 30 30 0 0 0-58-6 20 20 0 0 0 2 50z" {S}/>',
 'branch':f'<circle cx="36" cy="26" r="10" {S}/><circle cx="36" cy="94" r="10" {S}/><circle cx="84" cy="44" r="10" {S}/><path d="M36 36v48M84 54c0 20-48 14-48 30" {S}/>',
})
META = dict(n=6, slug='c00l6', label='Course 0 · Lesson 6', module='Git and GitHub',
  title='Git: commit, push and pull', h1='Git: commit, push and pull',
  yt_title='Git and GitHub for Complete Beginners: Commit, Push and Pull | Course 0, Lesson 6',
  next_title='Installing software')
SL, slide = mk()
N = []
def s(title, body, narr, **kw): slide(title, body, **kw); N.append(narr)

s('Git: commit, push and pull', '''
<div class="kicker">Course 0 · Git and GitHub · Lesson 6</div>
<h1 class="big">Git:<br>Commit, Push<br>and <span class="hl">Pull</span></h1>
<div class="sub">Save every version of your work, and share it.</div>''',
"Every AI project you'll ever see lives in Git, and most of them on GitHub. Git saves every version of your work, so you can always go back. GitHub keeps a copy online, so you can share it and never lose it. Today you learn the handful of commands you'll use every day.", kind='title', ria='hero')

s('Why not just save files?', '''
<div class="two">
 <div class="cardx bad"><div class="ch">Without Git</div>model_final.ipynb<br>model_final_v2.ipynb<br>model_final_REAL.ipynb<br><b>Which one worked?</b></div>
 <div class="cardx good"><div class="ch">With Git</div>One file: model.ipynb<br>Every version saved<br>A note on each change<br><b>Go back any time</b></div>
</div>''',
"You've probably seen folders like this: model final, model final v2, model final real. Which one worked? Nobody remembers. With Git you keep one file. Every version is saved, each with a short note saying what changed, and you can go back to any of them.")

s('Three words to know', tiles([
 ('script','Repository','A project folder Git watches'),
 ('save','Commit','A saved snapshot, with a note'),
 ('cloud','Remote','A copy online, such as GitHub')], cols=3, size=84),
"Three words. A repository, or repo, is a project folder that Git is watching. A commit is a saved snapshot of that folder, with a short message. And a remote is a copy of the repo somewhere else, usually on GitHub.")

s('Tell Git who you are', code(['$ git config --global user.name "Ria"','$ git config --global user.email "ria@example.com"','# once per machine: every commit carries your name']),
"Before your first commit, tell Git who you are. git config, dash dash global, user dot name, then your name in quotes. Then the same for user dot email. You do this once per machine, and every commit you make will carry your name.")

s('Start a repository', code(['$ mkdir my_project && cd my_project','$ git init','> Initialized empty Git repository in .../my_project/.git/','$ git status','> nothing to commit']),
"To start, make a folder, move into it, and run git init. Git creates a hidden folder called dot git, where it keeps the whole history. Then git status: the command you'll run most. It tells you what has changed since your last commit.")

s('Add, then commit', '''
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:24px;margin-bottom:24px">
 <div class="cardx"><div class="ch">1 · Change</div>Edit or create files</div>
 <div class="cardx"><div class="ch">2 · git add</div>Choose what goes in</div>
 <div class="cardx good"><div class="ch">3 · git commit</div>Save the snapshot</div>
</div>''' + code(['$ git add notes.txt','$ git commit -m "Add first notes"']),
"Saving a version takes two steps. First, git add, followed by the files you want to include. Then git commit, dash m, with a short message in quotes. Think of add as putting things in the box, and commit as sealing the box and writing a label on it.")

s('Look at the history', code(['$ git log --oneline','> 3f2a1c9 Fix the data path','> 9b7e0d4 Add the training loop','> 1c4d8e2 Add first notes']),
"git log shows your history. Add dash dash oneline for one line per commit: a short code that identifies it, and your message. Good messages say what changed, like fix the data path. That's why your notes matter: they're how you find your way back.")

s('GitHub: your copy online', '''
<div class="two">
 <div class="cardx"><div class="ch">Git</div>The tool<br>Runs on your machine<br>Keeps the history</div>
 <div class="cardx good"><div class="ch">GitHub</div>A website<br>Stores repos online<br>Share, back up, collaborate</div>
</div>''',
"Git and GitHub are different things. Git is the tool on your machine that keeps the history. GitHub is a website that stores repositories online. It's your backup, your portfolio, and where you'll find the code for almost every AI paper and library.")

s('Clone, push and pull', table([
 ['<b>git clone</b> URL','Copy a repo from GitHub to your machine'],
 ['<b>git push</b>','Send your new commits up to GitHub'],
 ['<b>git pull</b>','Bring new commits down from GitHub']], head=['Command','What it does'], fs=40),
"Three commands connect you to GitHub. git clone, followed by a repo's web address, copies a whole project to your machine, history included. git push sends your new commits up to GitHub. And git pull brings down commits that others, or you on another machine, have pushed.")

s('Keep secrets and big data out', code(['# .gitignore: files Git should never track','data/','*.csv','.env','.venv/']) +
 '<div class="note c">Anything you push to a public repo, <span class="hl">the whole world can read.</span></div>',
"One rule protects you. Never commit passwords, API keys, or large datasets. List them in a file called dot gitignore, and Git will leave them alone. Anything you push to a public repo, the whole world can read, and it stays in the history.")

s('Your guided lab', '''
<div class="quote" style="font-size:80px">Prompts and hints,<br><span class="hl">never the full answer.</span></div>
<div class="note">Make a repo in Colab, commit twice, read your history, and clone a real project from GitHub. Link in the description.</div>''',
"In the lab, you'll make a repository in Colab, commit twice, read your history, and clone a real project from GitHub. Prompts and hints, never the full answer.")

s('Recap and your quiz', recap([
 'Git saves versions; GitHub keeps a copy online',
 'Daily loop: git status, git add, git commit',
 'clone to copy, push to send, pull to fetch; never commit secrets'], META['next_title']),
"Let's recap. Git saves every version of your work, and GitHub keeps a copy online. Your daily loop is status, add, commit. Clone copies a project, push sends your commits up, and pull brings new ones down. And never commit secrets. Take the quiz, and next time we look at installing software properly.", kind='recap')

LAB = [
 dict(t="Tell Git who you are",
  goal="Goal: Git knows your name and email in this Colab session.",
  hints=["Use <code>git config --global</code> twice: once for <code>user.name</code>, once for <code>user.email</code>. Put each value in quotes.",
         "Check it worked: <code>git config --global --list</code> prints what you set. Colab forgets this when the session ends, so you'll repeat it next time."]),
 dict(t="Make a repository",
  goal="Goal: a folder called <code>/content/my_project</code> that Git is watching.",
  hints=["Make the folder, then move into it with <code>%cd</code>. Remember from Lesson 2: a <code>!cd</code> line doesn't stay.",
         "One Git command turns the current folder into a repository. Then <code>git status</code> should say there's nothing to commit yet."]),
 dict(t="Make your first commit",
  goal="Goal: a file <code>notes.txt</code> saved in a commit with a clear message.",
  hints=["Create the file with one line of text, using <code>echo</code> and redirection from Lesson 3.",
         "Run <code>git status</code>: the file shows as untracked. Add it, then commit with <code>-m</code> and a message in quotes.",
         "Run <code>git status</code> again: it should say the working tree is clean."]),
 dict(t="Commit a change and read the history",
  goal="Goal: two commits in your history, each with its own message.",
  hints=["Add a second line to <code>notes.txt</code> with <code>&gt;&gt;</code>. Which redirection appends instead of overwriting?",
         "Repeat add and commit with a new message. Then show the history, one line per commit."]),
 dict(t="Clone a real project",
  goal="Goal: a copy of a public GitHub project in <code>/content</code>, and a look at its history.",
  hints=["Move back to <code>/content</code> first, so you don't clone inside your own repo.",
         "<code>git clone</code> takes a web address. Try <code>https://github.com/octocat/Hello-World</code>, GitHub's own practice repo.",
         "Move into the new folder and show its history the same way you did for yours."]),
]
QUIZ = []  # Quiz questions and answer key are kept privately (Google Drive), not in this repo.
FAQ = [
 ("Do I need to install Git?","Not in Colab: it's already there. On Ubuntu, install it with sudo apt install git. On a Mac, typing git in the Terminal offers to install it. On Windows, use Git for Windows or Git inside WSL."),
 ("Why does git commit say 'Please tell me who you are'?","Git needs your name and email before the first commit. Set them with git config --global user.name and user.email."),
 ("I forgot git add. What happens?","Nothing gets committed: Git only saves what you added. Run git status to see what's waiting, add it, then commit."),
 ("How do I write a good commit message?","Short, and say what changed: 'Fix the data path' or 'Add a validation split'. Not 'update' or 'stuff'."),
 ("Why does git push ask for a password, then refuse mine?","GitHub no longer accepts your account password for pushing. Use a personal access token from GitHub's settings instead, or set up an SSH key. We cover both later in the course."),
 ("What's the difference between git pull and git clone?","clone copies a whole repo you don't have yet, once. pull brings new commits into a repo you already cloned."),
 ("Is my code public on GitHub?","Only if you make the repository public. You can make it private when you create it, and change it later in its settings."),
 ("I committed an API key by mistake. What should I do?","Treat the key as leaked: cancel it and create a new one at the service it belongs to. Deleting the file in a new commit isn't enough, because the old commit still contains it."),
 ("Should I put notebooks in Git?","Yes, but clear large outputs first, and keep datasets out with .gitignore. Store data in Drive or a dataset service instead."),
 ("What is a branch?","A separate line of work, so you can try something without disturbing the main version. You'll meet branches later; one line of commits is all you need for now."),
]
