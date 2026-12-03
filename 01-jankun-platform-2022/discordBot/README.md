# myJankun — Discord bot

Discord front-end of [myJankun](../README.md). Built with Node.js, discord.js 14 and axios.

It registers the slash commands declared in [`src/config.js`](src/config.js) at startup,
then forwards each command to the myJankun web API (`http://localhost:5000/api/...`,
see [`src/services/API`](src/services/API)) and replies with the result.

| Command | API call |
|---|---|
| `/ping` | — (replies "Pong!") |
| `/help [command]` | — (help texts in [`src/commands/help`](src/commands/help)) |
| `/register username email` | `POST /api/users` (stores your Discord id) |
| `/build job_uuid file` | `POST /api/builds` with the attachment URL of your `.zip` |
| `/job create name template binary_name [bin]` | `POST /api/jobs` |
| `/job get [uuid]`, `/job gettests job_uuid` | `GET /api/jobs[/<uuid>]`, `GET /api/jobs/<uuid>/tests` |
| `/job addtest name job [input\|input_file] [output\|output_file]` | `POST /api/tests` |
| `/template create job name file` | `POST /api/jobs/template` |
| `/tests get uuid` | test lookup through `/api/tests` (shown as an embed) |

## Run

```bash
npm install
npm start          # node src/index.js
```

Before starting, replace the `<DISCORD_BOT_TOKEN>` placeholder in `src/config.js` with
your own bot token and set `CLIENT_ID` to your application id. Never commit a real token.
