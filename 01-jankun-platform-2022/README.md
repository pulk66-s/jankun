<p align="center">
  <a href="" rel="noopener">
 <img width=200px height=200px src="img/Jankun.png" alt="Project logo"></a>
</p>

<h3 align="center">My Jankun</h3>

---

<p align="center"> Here is my Jankun, a small project to learn more about Jenkins and to let { Epitech } student have some automised tests.
    <br> 
</p>

## 📝 Table of Contents

- [About](#about)
- [Architecture](#architecture)
- [How a build is graded](#grading)
- [Test format](#test-format)
- [Configuration](#configuration)
- [Running it](#running)
- [Limitations](#limitations)

## 🧐 About <a name = "about"></a>

This repository handles all the things about Jankun. Discord Bot, website, configs and others...

myJankun (October–November 2022) is a small automated-testing platform: students
send their project as a `.zip` to a Discord bot, a Jenkins job builds it and runs a
list of input / expected-output tests on it, and the report is e-mailed back to them.
Jobs (one per exercise) are created from Jenkins XML templates, tests are added to a
job from Discord, and each new test is first run against the job's reference binary
before it is accepted.

## 🏗️ Architecture <a name = "architecture"></a>

| Part | Stack | Role |
|---|---|---|
| [`discordBot/`](discordBot/) | Node.js, discord.js 14, axios | Slash commands; forwards everything to the web API |
| [`webApi/`](webApi/) | Python, Flask, MariaDB (`mysql-connector-python`), `python-jenkins`, PyJWT | Users, jobs, tests and builds; talks to Jenkins and sends e-mails |
| [`jankun/`](jankun/) | Jenkins job XML, Python, shell | Job templates, a job generator, and the test runner executed inside Jenkins |

```
Discord user ──/build──▶ discordBot ──HTTP──▶ webApi (Flask :5000) ──buildWithParameters──▶ Jenkins (:8080)
                                                 ▲   │                                         │
                                                 │   └── MariaDB (users, jobs, tests)          │
                                                 └──────── POST log.txt (callback) ◀───────────┘
                                                 │
                                                 └──▶ e-mail report to the user (Sendinblue / Brevo API)
```

### Discord commands

Defined in [`discordBot/src/config.js`](discordBot/src/config.js) and dispatched by
[`commandParser.js`](discordBot/src/commands/commandParser.js):

- `/ping`, `/help [command]`
- `/register username email` — links your Discord account to a user (the e-mail receives build reports)
- `/build job_uuid file` — upload a `.zip` of your project and launch a build
- `/job create name template binary_name [bin]` — create a job from an XML template, optionally with a reference binary
- `/job get [uuid]`, `/job gettests job_uuid`
- `/job addtest name job [input|input_file] [output|output_file]` — add a test case
- `/template create job name file`, `/tests get uuid`

### Web API routes

Registered in [`webApi/src/Routes`](webApi/src/Routes):

| Route | Methods | Purpose |
|---|---|---|
| `/api/ping` | GET | health check |
| `/api/users/`, `/api/users/<uuid>` | POST, GET, PUT, DELETE | user CRUD (`name`, `email`, `discord_id`) |
| `/api/jobs/`, `/api/jobs/<uuid>` | POST, GET, DELETE | create a job (DB row + Jenkins job from `jankun/xml/<template>.xml`), list, delete |
| `/api/jobs/<uuid>/tests` | GET | validated tests of a job |
| `/api/jobs/template/` | POST | store a test template archive for a job |
| `/api/tests/`, `/api/tests/<uuid>` | POST, GET, DELETE | create a test (input/output as text or as file URLs) |
| `/api/tests/valid/<uuid>` | GET | callback: mark a test as valid and append it to the job's test list |
| `/api/builds/` | POST | download the submitted zip and trigger the Jenkins build |
| `/api/builds/sendreport/<uuid>` | POST | callback from Jenkins with `log.txt`; e-mails it to the user |

The database schema is in [`webApi/sql/create.sql`](webApi/sql/create.sql)
(`User`, `Job`, `Test`, with soft-delete `archived` flags and a `valid` flag on tests).

## ⚙️ How a build is graded <a name = "grading"></a>

1. `/build` sends the Discord attachment URL and your Discord id to `POST /api/builds/`.
2. The API downloads the zip, packs the test runner from `jankun/testSrc/defaultProject/`
   together with the job's test list, and calls Jenkins `buildWithParameters` with
   `project.zip`, `tests.zip`, `binaryName`, `callback_url` and `user_uuid`.
3. The Jenkins job ([`jankun/xml/defaultProjectJob.xml`](jankun/xml/defaultProjectJob.xml))
   unzips the project and runs `make`, builds the test runner, runs `./tests <binaryName>`
   and POSTs the resulting `log.txt` back to the API.
4. The API e-mails the log (passed tests, failed tests with expected vs. actual output,
   success percentage) to the user's registered address.

When a test is added with `/job addtest`, the API first triggers a `testDefaultBinary`
Jenkins job with the job's reference binary; only when that job calls back
`/api/tests/valid/<uuid>` is the test marked valid and appended to the list used for
grading. (The `testDefaultBinary` job definition itself is not part of this repository.)

## 🧪 Test format <a name = "test-format"></a>

The runner is [`jankun/testSrc/defaultProject/main.py`](jankun/testSrc/defaultProject/main.py).
A test list is a text file where each record starts with `%§%§%§` and separates the
command-line arguments from the expected stdout with `<<>>`
(example from [`jankun/tests/projects/put args`](jankun/tests/projects/put%20args)):

```
%§%§%§Hello<<>>Hello

%§%§%§Hello World From File<<>>Hello
World
From
File
```

Each record runs `./<binary> <input>` and compares its stdout with the expected text
exactly. [`jankun/testSrc/my_put_args`](jankun/testSrc/my_put_args) and
[`my_concat_args`](jankun/testSrc/my_concat_args) are the small C exercises used to try it.

## 🔧 Configuration <a name = "configuration"></a>

No real credentials are stored in this repository. Values that were hard-coded at the
time have been replaced in the history by placeholders, which you must fill in locally:

| Where | Placeholder | Meaning |
|---|---|---|
| `discordBot/src/config.js` | `<DISCORD_BOT_TOKEN>` (plus your application's `CLIENT_ID`) | Discord bot token |
| `webApi/src/Services/Build.py` | `<JENKINS_TOKEN>` | Jenkins API token used to trigger builds |
| `webApi/src/Utils/Mail.py` | `<BREVO_API_KEY>` | Sendinblue / Brevo transactional e-mail API key |
| `jankun/launchBuild.sh` | `<JENKINS_TOKEN>` | same, for the manual test script |

Everything else is read from a `.env` file with `python-dotenv` (the API loads it from
two levels above `webApi/src`, i.e. this folder; `JobGenerator.py` loads it from the
current directory):

```dotenv
DB_HOST=...
DB_USER=...
DB_PASSWORD=...
DB_NAME=Jankun
JENKINS_URL=http://localhost:8080
JENKINS_USERNAME=...
JENKINS_PASSWORD=...
JENKINS_ADMIN_TOKEN=...
ENCRYPT_SALT=...           # salt for password hashing, also used as the JWT secret
```

With Docker Compose, the API and database containers read `webApi/docker/.api.env`
and `webApi/docker/.db.env`. All `*.env` files are git-ignored.

## 🚀 Running it <a name = "running"></a>

Requires a Jenkins server (with the *Workspace Cleanup* plugin), MariaDB, Python 3 and Node.js.

```bash
# Database
cd webApi && ./scripts/db/create.sh <db_user> <db_password>

# Web API (Flask on :5000)
cd webApi && ./scripts/install.sh && ./scripts/launch.sh
# ...or API + MariaDB with Docker Compose
cd webApi && ./scripts/docker/launch.sh

# Create a Jenkins job from a template by hand
cd jankun && pip install -r requirements.txt && python3 JobGenerator.py <job-name> xml/defaultProjectJob.xml

# Discord bot
cd discordBot && npm install && npm start
```

## ⚠️ Limitations <a name = "limitations"></a>

This was a three-week learning project and is kept as it was:

- URLs (`localhost:5000`, `localhost:8080`) are hard-coded, and several paths are relative to the working directory.
- SQL queries are built by string formatting (not parameterised).
- Grading compares stdout exactly; there is no timeout or sandboxing beyond what Jenkins provides.
- There are no automated tests for the platform itself.
