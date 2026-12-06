# DevProject

A Quill for [Cloudmorrow](https://github.com/Cloudmorrow/cloudmorrow): your
software projects, each with its git repository, its notes, its tasks and
its secrets, on every machine you work on.

There is one list, **Projects**. A project's page is what you work with:
its name, what it is about, its repository, its board and its secrets. The
board is the project's tasks in their lanes, To Do, Doing and Done: the plus
on a lane adds a task there, the circle moves one along, and a task is
dragged from lane to lane. The gear in the page's corner is the project's
**Settings**: its status and dates, who can see it, its history, and
deleting it. **Board** beside the list is the tasks of every project of
yours together, each saying which project it is on. (The board on a
project's page comes with Cloudmorrow 0.113.0; an older server lists the
project's tasks there instead.)

## Secrets

A project's secrets are a table: the names down, the environments across.

| Name | development `.env` | production `.env.production` | test `.env.test` |
| --- | --- | --- | --- |
| `DATABASE_URL` | •••••••• | •••••••• | + |
| `STRIPE_KEY` | •••••••• | •••••••• | + |

- **Tap a cell** to set, change or remove that value. Values are dots until
  you press Show values.
- **Add secret** asks for the name and its value, and you tick the
  environments it goes into: one, or several at once.
- **Import .env** reads a file in, **Export .env** saves an environment as
  one. `.env` is `development`, `.env.production` is `production`,
  `.env.test` is `test`; any other `.env.<name>` is one more environment,
  `<name>`, and gets its own column. `.env.example` and other templates, and
  any file git tracks, are left alone.
- **In a terminal**, the two commands that do the same are on the project's
  page with a button to copy them.

There are no vaults to name or pick: a project is its own place for its
secrets, and renaming the project moves nothing. They are sealed under the
server's key and are yours: another person on the project has their own.
Installing DevProject installs the Secrets Quill, which is how a server
says it keeps secrets at all.

## On the command line

```
cd ~/code/myapp
cm devproject init                 # a project, and every .env file here read in
cm devproject list                 # your projects

# on another machine
cm devproject clone myapp          # the repository, then its .env files written
cm devproject update               # in the folder: git pull, then the .env files

cm devproject secrets                         # the names, and which environments have each
cm devproject secrets export myapp            # .env, .env.production, .env.test into the folder
cm devproject secrets import myapp            # and the same files read in
cm devproject secrets export -e production -f .env.production   # one environment, one file
cm devproject secrets set API_KEY abc123 -e development,production
```

- **Nothing local is lost.** `update` and `export` never take a key out of a
  `.env` file that the project does not have: that file is left as it is and
  named, until you `secrets import` it or pass `--force`. Files are written
  mode 600.
- **In the terminal app**, `s` on a project opens the same table (`a` adds,
  enter changes a cell, `r` empties it, `d` deletes a name, `v` shows the
  values); `i` inits a folder, `u` updates, `c` clones and `m` imports.

## Coming from 1.x

- **Vaults are gone from sight.** Each project keeps the secrets it had; the
  Vault field and the Project secrets tab are no longer there.
- **`.env` is `development` now**, where it was `local`. The first `update`,
  `secrets import` or `export` in a project's folder renames it for you and
  says so; on the web the project's page has a button, Make it development.
  `.env.prod` is still `prod`: `cm devproject secrets rename prod production`
  if you would rather have the usual name, and rename the file to match.
- **Cards are tasks**, and the board shows every project's at once.

## What it adds to your Cloudmorrow

| | |
| --- | --- |
| Datamodels | extends the foundational `project` with `devproject.repo` and `devproject.vault` (where its secrets are kept, never shown); introduces `devproject.card` (a task); uses `secret` |
| Screens | Projects (a list of projects: its board of tasks and its secrets on each one's page, the rest behind its gear), Board (the tasks of every project) |
| Requires | the Secrets Quill |
| Jobs, datasets, services, webhooks, APIs | none |

It contains no code: everything above is declared in [`quill.toml`](quill.toml).
What a list of projects does, on the page and on your machine, is
Cloudmorrow's own (the kit, and `checkout.py` in the core), the same for
every Quill that binds its projects' secrets.

## Working on it

See [CLAUDE.md](CLAUDE.md) and the skills in `.claude/skills/`. In short:

```
uv sync                  # .venv with Cloudmorrow and pytest
cm quill check           # the manifest, as a server would install it
cm quill test            # tests/, against the real record store and gate
cm quill dev --local     # a throwaway server here, reinstalled as you save
```

## Licence

AGPL-3.0-or-later.
