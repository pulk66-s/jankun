<p align="center">
  <a href="" rel="noopener">
 <img width=200px height=200px src="https://i.imgur.com/6wj0hh6.jpg" alt="Project logo"></a>
</p>

<h3 align="center">WebApi</h3>

---

<p align="center"> Flask + MariaDB API of myJankun: users, jobs, tests and builds, bridging Discord and Jenkins.
    <br> 
</p>

## 📝 Table of Contents

- [About](#about)
- [Getting Started](#getting_started)
- [Usage](#usage)
- [Built Using](#built_using)
- [Authors](#authors)
- [Acknowledgments](#acknowledgement)

## 🧐 About <a name = "about"></a>

This is the web api of the project, it's a flask app that serves the data to the web app and the discord app. It's containing all users informations.

## 🏁 Getting Started <a name = "getting_started"></a>

These instructions will get you a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

You need to install docker-compose to run the project. \
If you wants to launch it without docker, you need to install python3 and pip3. and install the requirements with `pip3 install -r requirements.txt` (or just use the ./scripts/install.sh script)


## 🔧 Running the tests <a name = "tests"></a>

There is no tests for now

## 🎈 Usage <a name="usage"></a>

Configuration comes from environment variables loaded from a `.env` file (see the
[project README](../README.md#configuration)): `DB_HOST`, `DB_USER`, `DB_PASSWORD`,
`DB_NAME`, `JENKINS_URL`, `JENKINS_USERNAME`, `JENKINS_PASSWORD`, `JENKINS_ADMIN_TOKEN`,
`ENCRYPT_SALT`. The `<JENKINS_TOKEN>` and `<BREVO_API_KEY>` placeholders in
`src/Services/Build.py` and `src/Utils/Mail.py` must be replaced locally.

```bash
./scripts/db/create.sh <db_user> <db_password>   # create the schema from sql/create.sql
./scripts/install.sh && ./scripts/launch.sh       # flask run --host 0.0.0.0 (port 5000)
# or, with Docker Compose (API + MariaDB; reads docker/.api.env and docker/.db.env)
./scripts/docker/launch.sh
```

The routes are listed in the [project README](../README.md#architecture).

## ⛏️ Built Using <a name = "built_using"></a>

- [MariaDB](https://mariadb.org/) - Database
- [Flask](https://flask.palletsprojects.com/en/1.1.x/) - API Framework

## ✍️ Authors <a name = "authors"></a>

- [@pulk66-s](https://github.com/pulk66-s) - Idea & Initial work

## 🎉 Acknowledgements <a name = "acknowledgement"></a>

- Big thanks to Leo Sarochard for the initial idea
