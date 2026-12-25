# Code sync

`Code/` and Studio stay in sync without Rojo, through Studio's built-in **Script Sync**. It is two-way: a change to a file appears in Studio, and a script edited in Studio appears in the file. Guide: https://create.roblox.com/docs/en-us/scripting/sync

**Status:** on and tested in both directions (2026-12-23).

## Folder mapping

| Folder in `Code/` | Folder in Studio | Holds |
|---|---|---|
| `Code/Server/Server` | `ServerScriptService.Server` | Server-only code |
| `Code/Client/Client` | `ReplicatedStorage.Client` | Client code |
| `Code/Shared/Shared` | `ReplicatedStorage.Shared` | Modules used by both |
| `Code/Tools` | Nothing, it does not sync | Tools for working in Studio: building the map, and bots for playtests |

Script Sync treats the chosen directory as the parent and creates the synced folder inside it, which is why each name appears twice. Files placed directly in `Code/Server`, `Code/Client` or `Code/Shared` do not sync.

There is one entry script on the server and one on the client. Everything else is a ModuleScript.

## Switching it on (once, in Overclocked DEV)

For each Studio folder in the table:

1. Right-click it in the Explorer and choose **Script Sync > Sync with Directory…**
2. Choose `Code/Server`, `Code/Client` or `Code/Shared` to match. Studio creates the inner folder itself.

Studio remembers this and resumes syncing when the place is reopened.

## File names

| File | Becomes in Studio |
|---|---|
| `name.luau` | ModuleScript |
| `name.server.luau` | Script, RunContext Server |
| `name.client.luau` | Script, RunContext Client |
| `name.local.luau` | LocalScript |
| `name/` | Folder |
| `name/init.*.luau` | Script with children |

## Rules

- While sync is on, make each edit in one place only and let Script Sync carry it over.
- While sync is off, write every script to both places and compare them afterwards.
- Only scripts and folders sync. Keep models, parts and other instances out of the synced folders.
- Don't put attributes or tags on synced scripts, because Script Sync ignores them and they can be lost.
- If Studio reports a conflict on opening, compare both sides before choosing **Keep Studio** or **Keep Disk**.
